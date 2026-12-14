"""Loaders: one small function per file format. Each turns a raw file into text, tables or both.

  wiki         Confluence-style HTML export  -> prose (headings become "## ")
  pdf          text PDF (pypdf)               -> prose. Pages with almost no text are scans: they go to OCR.
  scans        scanned pages wrapped in a PDF -> OCR -> prose
  docx         Word (WordprocessingML, read with zipfile: no extra library)
  email        .eml (RFC 5322) with attachments -> one prose doc per thread, attachments as their own docs
  chat         Slack-style export: <channel>/<day>.json -> one prose doc per channel
  transcripts  .vtt and .txt call transcripts -> prose
  sheets       .xlsx (openpyxl) and .csv      -> tables (structured data goes to SQL, not to the KB)
  forms        form images (.png)             -> OCR -> one table row per form
  db           .sqlite copied as is; the .sql dump and per-table .csv files are the same data, so they are skipped
  logs, records  .jsonl                       -> tables
A loader never decides what to keep. It reports what it saw; clean.py decides.
"""
import csv
import datetime as dt
import email
import email.utils
import html
import io
import json
import re
import zipfile
from collections import Counter
from email import policy as email_policy
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree

from .model import Doc, Finding
from .source import as_list


class Loaded:
    """What loading one or more raw files gave: prose docs, tables, findings and the naive raw text."""

    def __init__(self):
        self.docs, self.tables, self.findings, self.skipped = [], {}, [], []
        self.raw_chars = 0        # characters a "dump everything into the prompt" approach would send

    def table(self, name: str, rows: list, origin: str):
        if rows:
            self.tables.setdefault(name, {"rows": [], "origin": origin})["rows"].extend(rows)


# ---- HTML ---------------------------------------------------------------------------------------

class _HTMLText(HTMLParser):
    BLOCK = {"p", "div", "br", "tr", "li", "section", "article", "header", "footer", "nav", "ul", "ol", "table",
             "h1", "h2", "h3", "h4", "h5", "h6", "pre", "blockquote"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.links, self.title, self._skip, self._in_title, self._cells = [], [], "", 0, False, None

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self._skip += 1
        elif tag == "title":
            self._in_title = True
        elif tag in ("h1", "h2", "h3"):
            self.out.append("\n## ")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag == "tr":
            self._cells = []
        elif tag in ("td", "th") and self._cells is not None:
            self._cells.append("")
        elif tag == "a":
            href = dict(attrs).get("href") or ""
            if href and not href.startswith(("#", "mailto:")):
                self.links.append(href)
        if tag in self.BLOCK and tag not in ("li", "h1", "h2", "h3"):
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._skip = max(0, self._skip - 1)
        elif tag == "title":
            self._in_title = False
        elif tag == "tr" and self._cells is not None:
            self.out.append("\n" + " | ".join(c.strip() for c in self._cells) + "\n")
            self._cells = None
        if tag in self.BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if self._skip:
            return
        if self._in_title:
            self.title += data
        elif self._cells is not None and self._cells:
            self._cells[-1] += data
        elif self._cells is None:
            self.out.append(data)


def html_to_text(raw: str) -> tuple[str, list, str]:
    """(text with "## " headings, link targets, <title>)."""
    p = _HTMLText()
    p.feed(raw)
    lines = [re.sub(r"[ \t\r\f\v]+", " ", line).strip() for line in "".join(p.out).splitlines()]
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
    text = re.sub(r"^## *\n+", "## ", text, flags=re.M)          # a heading whose text came after a newline
    return text, p.links, html.unescape(p.title.strip())


def confluence_body(page: str):
    """The article of a Confluence export page (div#main-content), or None when the page has no such div."""
    start = page.find('id="main-content"')
    if start < 0:
        return None
    ends = [i for i in (page.find('class="labels-section"', start), page.find('id="footer"', start)) if i > 0]
    return "<div " + page[start:min(ends) if ends else len(page)]


# ---- PDF and DOCX -------------------------------------------------------------------------------

def _looks_like_heading(line: str, nxt: str) -> bool:
    words = line.split()
    return (0 < len(words) <= 10 and len(line) <= 80 and line[:1].isupper() and not line.endswith((".", ",", ";", ":"))
            and "|" not in line and len(nxt) > len(line))


def pdf_pages(stream) -> tuple[list, list, list]:
    """(text of each page, rotation of each page, the images on each page as PNG/JPEG bytes). stream: a path or file."""
    from pypdf import PdfReader
    reader = PdfReader(stream)
    texts, rotations, images = [], [], []
    for page in reader.pages:
        try:
            texts.append(page.extract_text() or "")
        except Exception:
            texts.append("")
        rotations.append(int(page.get("/Rotate", 0) or 0) % 360)
        try:
            images.append([img.data for img in page.images])
        except Exception:
            images.append([])
    return texts, rotations, images


def repeated_page_lines(pages: list) -> set:
    """Lines that open or close most pages: running headers and footers ("Meridian - Confidential - Page 3")."""
    if len(pages) < 3:
        return set()
    counts = {}
    for text in pages:
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        for ln in set(lines[:2] + lines[-2:]):
            key = re.sub(r"\d+", "#", ln)
            counts[key] = counts.get(key, 0) + 1
    return {k for k, n in counts.items() if n >= max(3, 0.6 * len(pages))}


# Page furniture that gives itself away even on a one-page PDF: page numbers, print stamps, copyright, banners.
FURNITURE = re.compile(r"(?i)\bpage \d+ (of|/) \d+\b|uncontrolled when printed|^(\(c\)|©|copyright)\s*\d{4}"
                       r"|\bconfidential\b.{0,20}\binternal\b|\|\s*v\d+(\.\d+)*\s*$")


def pdf_to_text(pages: list) -> tuple[str, int]:
    """Join pages, drop repeated header/footer lines, and guess headings. Returns (text, header/footer lines removed)."""
    repeated, removed, out = repeated_page_lines(pages), 0, []
    for text in pages:
        lines = [ln.strip() for ln in text.splitlines()]
        filled = [i for i, ln in enumerate(lines) if ln]
        edges = set(filled[:2] + filled[-2:])
        for i, ln in enumerate(lines):
            if not ln:
                continue
            if re.sub(r"\d+", "#", ln) in repeated or (i in edges and FURNITURE.search(ln)):
                removed += 1
                continue
            nxt = next((x for x in lines[i + 1:] if x), "")
            out.append("## " + ln if _looks_like_heading(ln, nxt) else ln)
    text = "\n".join(out)
    text = re.sub(r"(?<=[a-z,])\n(?=[a-z])", " ", text)        # re-join lines a PDF wrapped mid-sentence
    return text, removed


W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def docx_to_text(path: Path) -> tuple[str, str]:
    """(text, title). Paragraphs with a Heading or Title style become "## " headings; tables become "a | b" rows."""
    with zipfile.ZipFile(path) as z:
        root = ElementTree.fromstring(z.read("word/document.xml"))
        title = ""
        if "docProps/core.xml" in z.namelist():
            core = ElementTree.fromstring(z.read("docProps/core.xml"))
            title = next((el.text or "" for el in core.iter() if el.tag.endswith("}title")), "")
    out = []
    body = root.find(W + "body")
    for block in (body if body is not None else []):
        if block.tag == W + "p":
            text = "".join(t.text or "" for t in block.iter(W + "t")).strip()
            style = block.find("%spPr/%spStyle" % (W, W))
            name = style.get(W + "val", "") if style is not None else ""
            if text:
                out.append(("## " + text) if re.match(r"(?i)heading|title", name) else text)
        elif block.tag == W + "tbl":
            for row in block.iter(W + "tr"):
                cells = ["".join(t.text or "" for t in c.iter(W + "t")).strip() for c in row.iter(W + "tc")]
                out.append(" | ".join(cells))
    return "\n".join(out), title


# ---- Email --------------------------------------------------------------------------------------

def parse_eml(raw: bytes) -> dict:
    msg = email.message_from_bytes(raw, policy=email_policy.default)
    body, attachments = "", []
    for part in msg.walk():
        if part.is_multipart():
            continue
        filename = part.get_filename()
        if filename:
            attachments.append({"name": filename, "data": part.get_payload(decode=True) or b""})
        elif part.get_content_type() == "text/plain" and not body:
            body = part.get_content()
        elif part.get_content_type() == "text/html" and not body:
            body = html_to_text(part.get_content())[0]
    people = [addr for h in ("From", "To", "Cc") for _, addr in email.utils.getaddresses([str(msg.get(h, ""))]) if addr]
    return {"subject": str(msg.get("Subject", "")), "from": str(msg.get("From", "")), "date": str(msg.get("Date", "")),
            "people": people, "body": body, "attachments": attachments, "acl": as_list(str(msg.get("X-Atlas-ACL", ""))),
            "mentions_attachment": bool(re.search(r"(?i)\b(attached|see attachment|enclosed)\b", body.split("\nOn ")[0]))}


# ---- Tables -------------------------------------------------------------------------------------

def snake(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_") or "col"


def unique_names(names: list) -> list:
    seen, out = {}, []
    for n in names:
        seen[n] = seen.get(n, 0) + 1
        out.append(n if seen[n] == 1 else "%s_%d" % (n, seen[n]))
    return out


TOTAL = re.compile(r"(?i)^\s*(grand\s+)?(sub)?totals?\b|^\s*sum\b")
NUM = re.compile(r"^-?[\d,]*\.?\d+$")
UNIT = re.compile(r"^\s*(-?[\d,]*\.?\d+)\s*([A-Za-z]+)\s*$")
UNITS = {"kb": ("GB", 1 / 1024 / 1024), "mb": ("GB", 1 / 1024), "gb": ("GB", 1), "tb": ("GB", 1024),
         "ms": ("hours", 1 / 3_600_000), "s": ("hours", 1 / 3600), "sec": ("hours", 1 / 3600), "min": ("hours", 1 / 60),
         "mins": ("hours", 1 / 60), "h": ("hours", 1), "hr": ("hours", 1), "hrs": ("hours", 1), "hours": ("hours", 1),
         "day": ("hours", 24), "days": ("hours", 24), "d": ("hours", 24),
         "g": ("kg", 0.001), "kg": ("kg", 1), "lb": ("kg", 0.45359237), "lbs": ("kg", 0.45359237),
         "mm": ("cm", 0.1), "cm": ("cm", 1), "in": ("cm", 2.54), "inch": ("cm", 2.54), "inches": ("cm", 2.54)}
DATE_FORMATS = [("%Y-%m-%d", "iso"), ("%Y/%m/%d", "ymd"), ("%d/%m/%Y", "dmy"), ("%m/%d/%Y", "mdy"), ("%d-%m-%Y", "dmy"),
                ("%d.%m.%Y", "dmy"), ("%d %b %Y", "text"), ("%d %B %Y", "text"), ("%b %d, %Y", "text"),
                ("%B %d, %Y", "text"), ("%d-%b-%Y", "text"), ("%d/%m/%y", "dmy"), ("%m/%d/%y", "mdy")]


def _number(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return v
    s = str(v).strip().replace("$", "").replace("€", "").replace("£", "")
    return float(s.replace(",", "")) if NUM.match(s) else None


def _date(v, prefer: str):
    """(ISO date, the format family) or (None, None). prefer = dmy or mdy decides 03/04/2026."""
    if isinstance(v, dt.datetime):
        return v.date().isoformat(), "native"
    if isinstance(v, dt.date):
        return v.isoformat(), "native"
    s = str(v).strip()
    if not re.search(r"\d", s) or len(s) > 20:
        return None, None
    fmts = sorted(DATE_FORMATS, key=lambda f: f[1] != prefer)
    for fmt, family in fmts:
        try:
            return dt.datetime.strptime(s, fmt).date().isoformat(), family
        except ValueError:
            continue
    return None, None


def clean_table(header: list, rows: list, where: str) -> tuple[list, list, list]:
    """Tidy one table. Returns (columns, rows as dicts, findings).

    Drops totals rows and exact duplicate rows, trims spaces, moves notes out of numeric columns,
    converts mixed units to one unit and mixed date formats to ISO dates.
    """
    findings, cols = [], unique_names([snake(h) for h in header])
    body, totals = [], 0
    for r in rows:
        r = [(c.strip() if isinstance(c, str) else c) for c in list(r) + [None] * (len(cols) - len(r))][:len(cols)]
        if all(c in (None, "") for c in r):
            continue
        first = next((c for c in r if c not in (None, "")), "")
        if isinstance(first, str) and TOTAL.match(first):
            totals += 1
            continue
        body.append(r)
    if totals:
        findings.append(Finding("totals-row", where, "%d totals row(s) removed" % totals, "fixed"))
    seen, unique = set(), []
    for r in body:
        key = json.dumps(r, default=str)
        if key not in seen:
            seen.add(key)
            unique.append(r)
    if len(unique) < len(body):
        findings.append(Finding("exact-duplicate", where, "%d duplicate row(s) removed" % (len(body) - len(unique)), "fixed"))
    body = unique
    columns = []
    for i, name in enumerate(cols):
        values = [r[i] for r in body]
        present = [v for v in values if v not in (None, "")]
        units = [UNIT.match(str(v)) for v in present if not isinstance(v, (int, float))]
        units = [m for m in units if m and m.group(2).lower() in UNITS]
        nums = [v for v in present if _number(v) is not None]
        dates = [_date(v, "dmy") for v in present]
        if present and len(units) >= 0.6 * len(present) and len({UNITS[m.group(2).lower()][0] for m in units}) == 1:
            base = UNITS[units[0].group(2).lower()][0]
            if len({m.group(2).lower() for m in units}) > 1:
                findings.append(Finding("mixed-units", where, "%s: %s -> %s" % (name, sorted({m.group(2) for m in units}), base), "fixed"))
            conv = []
            for v in values:
                m = UNIT.match(str(v)) if v not in (None, "") else None
                conv.append(round(float(m.group(1).replace(",", "")) * UNITS[m.group(2).lower()][1], 4)
                            if m and m.group(2).lower() in UNITS else _number(v) if v not in (None, "") else None)
            columns.append((name + "_" + base.lower(), conv))
        elif present and sum(1 for d in dates if d[0]) >= 0.6 * len(present) and len(nums) < len(present):
            families = {f for _, f in dates if f}
            prefer = "mdy" if any(re.match(r"^\d{1,2}/(1[3-9]|2\d|3[01])/", str(v)) for v in present) else "dmy"
            if len(families - {"native"}) > 1 or ("native" in families and len(families) > 1):
                findings.append(Finding("mixed-date-formats", where, "%s: %s -> ISO" % (name, sorted(families)), "fixed"))
            columns.append((name, [_date(v, prefer)[0] if v not in (None, "") else None for v in values]))
        elif present and len(nums) >= 0.6 * len(present) and len(nums) < len(present):
            findings.append(Finding("free-text-in-numeric-column", where, "%s: %d note(s) moved to %s_note"
                                    % (name, len(present) - len(nums), name), "fixed"))
            columns.append((name, [_number(v) if v not in (None, "") else None for v in values]))
            columns.append((name + "_note", [None if v in (None, "") or _number(v) is not None else str(v) for v in values]))
        else:
            columns.append((name, [(v.isoformat() if isinstance(v, (dt.date, dt.datetime)) else v) for v in values]))
    out_cols = unique_names([c for c, _ in columns])
    dict_rows = [{c: columns[j][1][i] for j, c in enumerate(out_cols)} for i in range(len(body))]
    return out_cols, dict_rows, findings


def xlsx_tables(path: Path, where: str) -> tuple[dict, list, str]:
    """{sheet name: (columns, rows)}, findings, and a naive text dump of every cell."""
    import openpyxl
    wb = openpyxl.load_workbook(path, data_only=True)
    tables, findings, dump = {}, [], []
    for ws in wb.worksheets:
        grid = [list(r) for r in ws.iter_rows(values_only=True)]
        dump.append("\n".join(",".join("" if c is None else str(c) for c in r) for r in grid))
        if ws.sheet_state != "visible":
            findings.append(Finding("hidden-sheet", where, "sheet %r is hidden: not loaded; ask the owner" % ws.title, "quarantined"))
            continue
        depth = 1
        top_merges = [m for m in ws.merged_cells.ranges if m.min_row <= 3 and m.max_col > m.min_col]
        if top_merges:
            depth = max(m.min_row for m in top_merges) + 1
            findings.append(Finding("merged-headers", where, "sheet %r: %d header rows joined" % (ws.title, depth), "fixed"))
            for m in top_merges:     # copy the merged label across the cells it spans
                for c in range(m.min_col, m.max_col + 1):
                    grid[m.min_row - 1][c - 1] = grid[m.min_row - 1][m.min_col - 1]
        if not grid:
            continue
        header = [" ".join(str(grid[r][c]).strip() for r in range(depth) if c < len(grid[r]) and grid[r][c] not in (None, ""))
                  for c in range(max(len(r) for r in grid))]
        cols, rows, f = clean_table(header, grid[depth:], where)
        findings += f
        tables[ws.title] = (cols, rows)
    return tables, findings, "\n".join(dump)


MOJIBAKE = re.compile("[ÃÂâ][\u0080-\u00bf€‚ƒ„…†‡ˆ‰Š‹ŒŽ‘’“”•–—˜™š›œžŸ]")


def decode_text(raw: bytes) -> tuple[str, str]:
    """Bytes to text: UTF-8 (with or without a BOM), else Windows-1252. Returns (text, encoding)."""
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw[3:].decode("utf-8"), "utf-8-sig"
    try:
        return raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        return raw.decode("cp1252", errors="replace"), "cp1252"


def csv_table(raw: bytes, where: str) -> tuple[list, list, list, str]:
    from .clean import fix_mojibake
    text, enc = decode_text(raw)
    findings = []
    fixed, n = fix_mojibake(text)
    if n:
        findings.append(Finding("encoding-mojibake", where, "%d broken character sequence(s) repaired" % n, "fixed"))
    if enc != "utf-8":
        findings.append(Finding("encoding", where, "read as %s" % enc, "fixed"))
    rows = list(csv.reader(io.StringIO(fixed)))
    if not rows:
        return [], [], findings, text
    cols, out, f = clean_table(rows[0], rows[1:], where)
    return cols, out, findings + f, text


# ---- Chat and transcripts -----------------------------------------------------------------------

def vtt_to_text(raw: str) -> str:
    """WEBVTT cues -> "Speaker: words" lines. Timings, cue numbers and the header are dropped."""
    out = []
    for block in re.split(r"\n\s*\n", raw.replace("\r\n", "\n")):
        lines = [ln for ln in block.strip().splitlines() if ln.strip()]
        lines = [ln for ln in lines if not ln.startswith(("WEBVTT", "NOTE")) and "-->" not in ln and not ln.strip().isdigit()]
        for ln in lines:
            m = re.match(r"<v ([^>]+)>(.*?)(</v>)?$", ln.strip())
            out.append("%s: %s" % (m.group(1), m.group(2).strip()) if m else ln.strip())
    merged = []
    for ln in out:   # one line per speaker turn: cues split sentences
        who = ln.split(":", 1)[0] if ":" in ln[:40] else None
        if merged and who and merged[-1].split(":", 1)[0] == who:
            merged[-1] += " " + ln.split(":", 1)[1].strip()
        else:
            merged.append(ln)
    return "\n".join(merged)


FILLER = re.compile(r"(?i)(?<![\w-])(um+|uh+|erm+|you know|i mean|sort of|kind of|like),?\s+(?=\w)")


def tidy_speech(text: str) -> tuple[str, int]:
    """Remove filler words from spoken text. Returns (text, fillers removed)."""
    return FILLER.subn("", text)


# ---- Who may read a conversation ------------------------------------------------------------------
# Documents carry an ACL in the catalogue. For mail threads, chat channels and call transcripts we look, in order:
#   1. the catalogue (an authored thread/transcript YAML with an acl);
#   2. the label the export put on the files: "acl" in MANIFEST.json, or in the file itself (an X-Atlas-ACL mail
#      header, "acl" on the channel in channels.json, a "NOTE acl:" line in a .vtt). A conversation spread over
#      many files is readable only by the groups EVERY file allows; one unlabelled file means no label;
#   3. otherwise we derive a CONSERVATIVE acl from the participants and log it for a person to review
#      (finding "acl-derived"):
#   - a public chat channel is readable by the company-wide groups (everyone could already read it);
#   - a mail thread, call or private channel is readable only by the groups EVERY known participant shares,
#     minus the company-wide groups, so a private conversation never becomes readable by the whole company.
# If nothing is left (for example Priya, in all-staff only, writing to the helpdesk), the conversation stays
# out of the KB. Functional mailboxes (helpdesk@, servicedesk@) and unknown people do not add or remove groups.

class People:
    def __init__(self, estate):
        self.groups, everyone = {}, None
        for p in estate.info.get("personas") or []:
            groups = set(as_list(p.get("groups")))
            name = str(p.get("name", ""))
            for key in (str(p.get("id", "")), name, name.lower().replace(" ", "."), str(p.get("email", ""))):
                if key:
                    self.groups[key.lower()] = groups
            if groups:
                everyone = groups if everyone is None else everyone & groups
        self.company_wide = everyone or set()

    def of(self, who: str):
        who = who.strip().lower()
        return self.groups.get(who) if who in self.groups else self.groups.get(who.split("@")[0])

    def acl(self, participants, public: bool = False) -> list:
        if public:
            return sorted(self.company_wide)
        known = [g for g in (self.of(p) for p in participants) if g is not None]
        if not known:
            return []
        shared = set.intersection(*known) - self.company_wide
        return sorted(shared)


def file_acl(labels: list) -> list:
    """The groups every file of one conversation allows. [] when any file has no label (deny by default)."""
    groups = [set(as_list(label)) for label in labels]
    if not groups or not all(groups):
        return []
    return sorted(set.intersection(*groups))


def _derive_acl(doc_acl: list, sid: str, participants, people, loaded, public=False, labels=()) -> list:
    if doc_acl:
        return doc_acl
    if file_acl(list(labels)):
        return file_acl(list(labels))
    if people is None:
        return []
    acl = people.acl(participants, public)
    if acl:
        loaded.findings.append(Finding("acl-derived", sid, "acl %s from %s" % (",".join(acl), "a public channel" if public
                                       else "%d participants" % len(set(participants))), "flagged"))
    return acl


# ---- The loaders ---------------------------------------------------------------------------------

PROSE_SUFFIX = {".md", ".txt", ".html", ".htm", ".pdf", ".docx"}


def _meta(catalogue: dict, sid: str) -> tuple[dict, list]:
    meta = dict(catalogue.get(sid) or {})
    return meta, as_list(meta.get("acl"))


def _title(meta, fallback):
    return str(meta.get("title") or fallback).strip()


def load_prose_file(path: Path, name: str, data: bytes, sid: str, fmt: str, catalogue: dict, ocr, loaded: Loaded):
    """A document file of any prose format. Used directly and for email attachments."""
    suffix = Path(name).suffix.lower()
    meta, acl = _meta(catalogue, sid)
    title, links, text = "", [], ""
    if suffix in (".html", ".htm"):
        page = data.decode("utf-8", errors="replace")
        text, links, title = html_to_text(page)
        body = confluence_body(page)
        if body is not None:                  # keep the <title>, drop breadcrumbs, page metadata and footer
            text, links, _ = html_to_text(body)
    elif suffix == ".docx":
        text, title = docx_to_text(io.BytesIO(data))
    elif suffix == ".pdf":
        pages, rotations, images = pdf_pages(io.BytesIO(data))
        scanned = [i for i, t in enumerate(pages) if len(t.strip()) < 25]
        if scanned and len(scanned) >= len(pages) / 2:
            fmt = "scan" if fmt in ("pdf", "scan") else fmt
            if any(rotations):
                loaded.findings.append(Finding("rotated-scan", sid or name, "pages rotated %s" % sorted(set(rotations) - {0}), "fixed"))
            try:
                text = ocr.read(path, sid, [img for imgs in images for img in imgs])
            except Exception as e:
                loaded.skipped.append({"path": name, "why": "ocr-missing: %s" % e})
                return
            loaded.raw_chars += len(text)
            text = "\n".join(ln for ln in text.splitlines() if not ln.strip() or len(re.findall(r"[A-Za-z]", ln)) >= 3)
            if text.count("|") >= 6 or len(re.findall(r"\S {3,}\S", text)) >= 6:
                loaded.findings.append(Finding("table-in-image", sid or name, "table layout in OCR text", "flagged"))
            text = "\n".join(("## " + ln) if _looks_like_heading(ln.strip(), "x" * 200) and len(ln.split()) <= 6 else ln
                             for ln in text.splitlines())
        else:
            text, removed = pdf_to_text(pages)
            if removed:
                loaded.findings.append(Finding("header-footer-repeat", sid or name, "%d running header/footer lines removed" % removed, "fixed"))
    else:
        text, _ = decode_text(data)
        if text.startswith("---"):
            text = re.sub(r"(?s)^---\n.*?\n---\n", "", text.replace("\r\n", "\n"))
        text = re.sub(r"^\s*# [^\n]*\n", "", text)        # the title is metadata, not a section
    if fmt != "scan":
        loaded.raw_chars += len(text)
    loaded.docs.append(Doc(id=sid or snake(Path(name).stem).replace("_", "-"), title=_title(meta, title or Path(name).stem),
                           fmt=fmt, path=name, text=text.strip(), meta={**meta, "links": links}, acl=acl))


def attachment_source(filename: str, thread: str, catalogue: dict) -> str:
    """Which catalogued document an attachment is: by id ('POL-210.pdf'), by title ('Remote_access_policy.pdf'),
    or, for a mail sent only to carry one document, the thread folder itself. "" when nothing matches."""
    stem = Path(filename).stem
    if stem in catalogue:
        return stem
    by_title = {snake(str(m.get("title", ""))): sid for sid, m in catalogue.items() if m.get("source_type") == "doc"}
    if snake(stem) in by_title:
        return by_title[snake(stem)]
    return thread if (catalogue.get(thread) or {}).get("source_type") == "doc" else ""


def load_email_thread(entries: list, sid: str, catalogue: dict, ocr, loaded: Loaded, people=None):
    """All .eml files of one thread -> one doc with a section per message, plus its attachments."""
    from .clean import strip_email
    meta, acl = _meta(catalogue, sid)
    sections, subject, stripped, kept, participants, labels = [], "", 0, 0, [], []
    for e in sorted(entries, key=lambda e: e.rel):
        raw = e.path.read_bytes()
        msg = parse_eml(raw)
        participants += msg["people"]
        labels.append(e.acl or msg["acl"])
        loaded.raw_chars += len(msg["body"])
        subject = subject or msg["subject"]
        body, n = strip_email(msg["body"])
        stripped += n
        kept += len(body.splitlines())
        sections.append("## %s, %s\n%s" % (msg["date"] or e.path.stem, re.sub(r"\s*<[^>]+>", "", msg["from"]), body.strip()))
        if msg["mentions_attachment"] and not msg["attachments"]:
            loaded.findings.append(Finding("orphan-attachment", sid, "%s says 'attached' but has no attachment" % e.rel, "flagged"))
        if re.search(r"-0000$|^[^+-]*\d:\d\d(:\d\d)?$", msg["date"].strip()):
            loaded.findings.append(Finding("timezone-ambiguity", sid, "%s: Date %r has no real time zone (-0000 means unknown)"
                                           % (e.rel, msg["date"]), "flagged"))
        for att in msg["attachments"]:
            att_id = attachment_source(att["name"], sid, catalogue)
            if not att_id:
                loaded.findings.append(Finding("orphan-attachment", sid, "attachment %s matches no catalogued document"
                                               % att["name"], "quarantined"))
            if Path(att["name"]).suffix.lower() in PROSE_SUFFIX:
                load_prose_file(e.path, e.rel + "/" + att["name"], att["data"], att_id, "attachment", catalogue, ocr, loaded)
    if stripped:
        loaded.findings.append(Finding("boilerplate-heavy", sid, "%d quoted/signature/disclaimer lines removed" % stripped, "fixed"))
    acl = _derive_acl(acl, sid, participants, people, loaded, labels=labels)
    loaded.docs.append(Doc(id=sid, title=_title(meta, subject or sid), fmt="email", path=entries[0].rel,
                           text="\n\n".join(sections), meta={**meta, "messages": len(entries),
                                                                   "quoted_lines": stripped,
                                                                   "quoted_share": stripped / max(1, stripped + kept)}, acl=acl))


def load_chat_channel(entries: list, channel: str, catalogue: dict, loaded: Loaded, people=None):
    """Slack-style export: one JSON list of messages per channel per day."""
    root = entries[0].path.parent.parent
    users, emails, public, channel_acl = {}, {}, True, []
    if (root / "users.json").exists():
        for u in json.loads((root / "users.json").read_text(encoding="utf-8")):
            users[u.get("id")] = u.get("real_name") or u.get("name") or u.get("id")
            emails[u.get("id")] = (u.get("profile") or {}).get("email") or u.get("name") or ""
    for name in ("channels.json", "groups.json"):          # Slack: groups.json and is_private mean private
        for c in json.loads((root / name).read_text(encoding="utf-8")) if (root / name).exists() else []:
            if c.get("name") == channel:
                public = name == "channels.json" and not c.get("is_private")
                channel_acl = as_list(c.get("acl"))
    sid = next((e.source for e in entries if e.source and e.source in catalogue), "") or channel
    meta, acl = _meta(catalogue, sid if sid in catalogue else channel)
    sections, count, low, posters = [], 0, 0, []
    for e in sorted(entries, key=lambda e: e.rel):
        msgs = json.loads(e.path.read_text(encoding="utf-8"))
        lines = []
        for m in msgs if isinstance(msgs, list) else []:
            text = str(m.get("text", "")).strip()
            loaded.raw_chars += len(text) + 20
            text = re.sub(r"<@(\w+)>", lambda u: "@" + str(users.get(u.group(1), u.group(1))), text)   # Slack mentions
            text = re.sub(r"<((?:https?|mailto):[^|>]+)(?:\|([^>]+))?>", lambda u: u.group(2) or u.group(1), text)
            if not text or m.get("subtype") in ("channel_join", "channel_leave", "bot_message"):
                continue
            count += 1
            posters.append(emails.get(m.get("user")) or str(m.get("user", "")))
            low += len(re.findall(r"\w+", text)) <= 3
            lines.append("%s: %s" % (users.get(m.get("user"), m.get("user_name") or m.get("user") or "someone"), text))
        if lines:
            sections.append("## %s\n%s" % (e.path.stem, "\n".join(lines)))
    if count:
        acl = _derive_acl(acl, sid, posters, people, loaded, public=public, labels=[e.acl or channel_acl for e in entries])
        loaded.docs.append(Doc(id=sid if sid in catalogue else "chat-" + snake(channel).replace("_", "-"), title=_title(meta, "#" + channel), fmt="chat",
                               path=str(Path(entries[0].rel).parent).replace("\\", "/"), text="\n\n".join(sections),
                               meta={**meta, "messages": count, "low_signal": low}, acl=acl))


def load_transcript(entry, catalogue: dict, loaded: Loaded, people=None):
    text, _ = decode_text(entry.path.read_bytes())
    loaded.raw_chars += len(text)
    note = re.search(r"(?m)^NOTE acl:(.*)$", text)
    speakers = re.findall(r"(?m)^\[([^\]]+)\]|<v\s+([^>]+)>", text)
    text = vtt_to_text(text) if entry.path.suffix.lower() == ".vtt" else text.replace("\r\n", "\n")
    text, fillers = tidy_speech(text)
    sid = entry.source or entry.path.stem
    meta, acl = _meta(catalogue, sid)
    acl = _derive_acl(acl, sid, [a or b for a, b in speakers], people, loaded,
                      labels=[entry.acl or as_list(note.group(1) if note else "")])
    loaded.docs.append(Doc(id=sid, title=_title(meta, entry.path.stem), fmt="transcript", path=entry.rel,
                           text="## Transcript\n" + text.strip(), meta={**meta, "fillers_removed": fillers}, acl=acl))


def parse_form(text: str) -> dict:
    """OCR text of a form -> {field: value} from "Label: value" lines."""
    row = {}
    for ln in text.splitlines():
        m = re.match(r"^\s*([A-Za-z][\w /()&.-]{1,40}?)\s*[:=]\s*(.+?)\s*$", ln)
        if m:
            row[snake(m.group(1))] = m.group(2)
    return row


def load_all(estate, ocr) -> Loaded:
    """Load every raw file in the manifest."""
    loaded, cat, people = Loaded(), estate.catalogue, People(estate)
    threads, channels, forms = {}, {}, {}
    for e in estate.entries:
        suffix = e.path.suffix.lower()
        if e.kind == "ocr-replay" or (e.kind == "chat" and e.path.name in ("users.json", "channels.json", "groups.json")):
            continue                                  # read by the OCR step and the chat loader, not on their own
        if not e.path.exists():
            loaded.skipped.append({"path": e.rel, "why": "listed in MANIFEST.json but missing"})
            continue
        if e.kind == "email" and suffix == ".eml":
            threads.setdefault(e.source or e.path.parent.name, []).append(e)
        elif e.kind == "chat" and suffix == ".json" and e.path.parent.name != "chat" and e.path.name not in ("users.json", "channels.json"):
            channels.setdefault(e.path.parent.name, []).append(e)
        elif e.kind == "transcripts" and suffix in (".vtt", ".txt"):
            load_transcript(e, cat, loaded, people)
        elif e.kind in ("wiki", "pdf", "scans", "docx", "md", "docs") and suffix in PROSE_SUFFIX:
            fmt = {"wiki": "wiki", "scans": "scan", "docx": "docx", "pdf": "pdf"}.get(e.kind, "md")
            if suffix in (".html", ".htm") and e.path.stem.lower() == "index":
                loaded.skipped.append({"path": e.rel, "why": "wiki index page (navigation only)"})
                continue
            load_prose_file(e.path, e.rel, e.path.read_bytes(), e.source, fmt, cat, ocr, loaded)
        elif e.kind == "sheets" and suffix == ".xlsx":
            tables, findings, dump = xlsx_tables(e.path, e.source or e.rel)
            loaded.raw_chars += len(dump)
            loaded.findings += findings
            for sheet, (cols, rows) in tables.items():
                loaded.table("sheet_%s_%s" % (snake(e.path.stem), snake(sheet)), rows, e.rel)
        elif e.kind == "sheets" and suffix == ".csv":
            cols, rows, findings, text = csv_table(e.path.read_bytes(), e.source or e.rel)
            loaded.raw_chars += len(text)
            loaded.findings += findings
            loaded.table("sheet_%s" % snake(e.path.stem), rows, e.rel)
        elif e.kind == "forms" and suffix in (".png", ".jpg", ".jpeg"):
            forms.setdefault(e.path.parent, []).append(e)
            try:
                text = ocr.read(e.path, e.source, [e.path.read_bytes()])
            except Exception as err:
                loaded.skipped.append({"path": e.rel, "why": "ocr-missing: %s" % err})
                continue
            loaded.raw_chars += len(text)
            row = parse_form(text)
            if row:
                row["source_file"] = e.rel
                template = re.sub(r"[-_]?\d+$", "", e.source or e.path.stem) or e.path.stem
                loaded.table("form_%s" % snake(template), [row], e.rel)
        elif e.kind == "db" and suffix in (".sqlite", ".db"):
            loaded.tables.setdefault("__sqlite__", {"rows": [], "origin": e.rel, "path": e.path})
        elif e.kind == "db":
            loaded.skipped.append({"path": e.rel, "why": "same data as the SQLite database (dump or per-table export)"})
        elif e.kind in ("logs", "records") and suffix == ".jsonl":
            lines = e.path.read_text(encoding="utf-8").splitlines()
            loaded.raw_chars += sum(len(ln) for ln in lines)
            rows = [json.loads(ln) for ln in lines if ln.strip()]
            loaded.table("%s_%s" % ("log" if e.kind == "logs" else "rec", snake(e.path.stem)), rows, e.rel)
        else:
            loaded.skipped.append({"path": e.rel, "why": "no loader for %s files in %s" % (suffix or "these", e.kind)})
    for sid, entries in sorted(threads.items()):
        load_email_thread(entries, sid, cat, ocr, loaded, people)
    for channel, entries in sorted(channels.items()):
        load_chat_channel(entries, channel, cat, loaded, people)
    loaded.findings += rotated_forms([e for entries in forms.values() for e in entries])
    return loaded


def rotated_forms(entries: list) -> list:
    """Paper forms are scanned the same way up. A scan whose orientation differs from most of the estate's form
    scans was scanned sideways: rotate it before OCR (tesseract --psm 0 can tell by how much), or send it to a
    person. Compare across all templates: one template's whole batch can be rotated."""
    try:
        from PIL import Image
    except ImportError:
        return []
    shapes = []
    for e in entries:
        with Image.open(e.path) as img:
            shapes.append((e, img.width > img.height))
    usual = Counter(wide for _, wide in shapes).most_common(1)[0][0] if shapes else None
    return [Finding("rotated-scan", e.source or e.path.stem, "%s is %s; the other scans are not" % (e.rel, "landscape" if wide
                    else "portrait"), "flagged") for e, wide in shapes if wide != usual]
