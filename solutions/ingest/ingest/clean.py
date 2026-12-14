"""Cleaning: decide what is fit for the knowledge base, and say why for everything else.

The three TODO(ingest) functions are the heart of the milestone:
  dedupe()            one copy of each document, and no copy-pasted twins
  resolve_versions()  only the version that is in force today
  redact()            no personal data or secrets in the KB
Everything else here is provided: boilerplate stripping, encoding repair, the ACL check (deny by default),
the prompt-injection scan, conflict flagging and the smaller detectors. Each one returns Findings, and
the ingest report compares the findings with the estate's defects.yaml.
"""
import datetime as dt
import hashlib
import re
from collections import Counter, defaultdict

from .model import Doc, Finding, tokens

# Most trustworthy copy first. Markdown and the wiki are maintained; a PDF is an export; a scan is OCR output.
RANK = {"md": 0, "wiki": 1, "docx": 2, "pdf": 3, "attachment": 4, "email": 5, "chat": 6, "transcript": 6, "scan": 7}
NEAR_DUPLICATE = 0.85


# ---- TODO(ingest) 1: duplicates ------------------------------------------------------------------

def normalize(text: str) -> str:
    """Lower case, letters and digits only, single spaces. Two copies that differ only in layout become equal."""
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


def shingles(text: str, k: int = 5) -> set:
    """The set of every run of k consecutive words. Similar texts share most of their shingles."""
    words = normalize(text).split()
    return {" ".join(words[i:i + k]) for i in range(max(1, len(words) - k + 1))}


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0


def preference(doc: Doc) -> tuple:
    """Bigger is better: current status, then the newest effective date, then the most trustworthy format."""
    return (str(doc.meta.get("status", "current")) == "current", str(doc.meta.get("effective", "")),
            -RANK.get(doc.fmt, 9))


def dedupe(docs: list) -> list:
    """Drop duplicate copies. Set doc.dropped on every copy you drop, and return the Findings.

    Only look at docs whose dropped is still "". Three passes, in this order:
      1. Same id, several formats (the wiki page, its PDF export, the scan of the print-out): keep the copy
         with the lowest RANK[fmt] (ties: the longer text). The others get dropped = "copy of <id> (<fmt> kept)".
         This is expected, so it is not a Finding.
      2. Exact duplicates across DIFFERENT ids: equal normalize(text). Keep the one with the biggest
         preference(); drop the other with dropped = "exact duplicate of <kept id>" and add
         Finding("exact-duplicate", <dropped id>, "same text as <kept id>", "dropped").
      3. Near duplicates across different ids: jaccard(shingles(a), shingles(b)) >= NEAR_DUPLICATE.
         Same rule, with "near duplicate of <kept id>" and Finding("near-duplicate", ...).
    Ties in preference(): keep the smaller id, so the result never depends on input order.
    """
    findings, live = [], [d for d in docs if not d.dropped]
    by_id = defaultdict(list)
    for d in live:
        by_id[d.id].append(d)
    for doc_id, copies in by_id.items():
        if len(copies) > 1:
            keep = min(copies, key=lambda d: (RANK.get(d.fmt, 9), -len(d.text)))
            for d in copies:
                if d is not keep:
                    d.dropped = "copy of %s (%s kept)" % (doc_id, keep.fmt)
    live = sorted((d for d in docs if not d.dropped), key=lambda d: d.id)

    def better(a, b):
        return a if (preference(a), b.id) > (preference(b), a.id) else b

    seen = {}
    for d in live:
        key = hashlib.sha256(normalize(d.text).encode("utf-8")).hexdigest()
        if key in seen:
            keep = better(seen[key], d)
            drop = d if keep is seen[key] else seen[key]
            drop.dropped = "exact duplicate of %s" % keep.id
            findings.append(Finding("exact-duplicate", drop.id, "same text as %s" % keep.id, "dropped"))
            seen[key] = keep
        else:
            seen[key] = d
    live = [d for d in live if not d.dropped]
    sh = {d.id: shingles(d.text) for d in live}
    for i, a in enumerate(live):
        for b in live[i + 1:]:
            if a.dropped or b.dropped:
                continue
            la, lb = len(sh[a.id]), len(sh[b.id])
            if min(la, lb) < 0.7 * max(la, lb):
                continue                  # very different lengths cannot reach the threshold
            if jaccard(sh[a.id], sh[b.id]) >= NEAR_DUPLICATE:
                keep = better(a, b)
                drop = b if keep is a else a
                drop.dropped = "near duplicate of %s" % keep.id
                findings.append(Finding("near-duplicate", drop.id, "near duplicate of %s" % keep.id, "dropped"))
    return findings


# ---- TODO(ingest) 2: versions --------------------------------------------------------------------

def title_family(title: str) -> str:
    """'VPN gateway rollback (2024)' and 'VPN gateway rollback v2' are the same family: 'vpn gateway rollback'."""
    t = re.sub(r"\(.*?\)", " ", title.lower())
    t = re.sub(r"\b(19|20)\d\d\b|\bv\d+(\.\d+)*\b|\b(draft|old|copy|final|new|updated)\b", " ", t)
    return " ".join(re.sub(r"[^a-z0-9]+", " ", t).split())


def version(value) -> tuple:
    """'3.10' -> (3, 10), so 3.10 is newer than 3.9 (as text it would not be)."""
    return tuple(int(n) for n in re.findall(r"\d+", str(value or "")))


def resolve_versions(docs: list, as_of: dt.date) -> list:
    """Keep only the version in force on as_of. Set doc.dropped on the others, and return the Findings.

    Only look at docs whose dropped is "" and that have a "status" in doc.meta (catalogued documents).
    Rules, in this order:
      1. status superseded -> dropped "superseded";
         Finding("superseded-version-still-live", id, "status superseded but still published as <fmt>", "dropped")
      2. status draft      -> dropped "draft";   Finding("draft-published", id, "a draft in a published place", "dropped")
      3. status stale      -> NOT dropped (it may be the only source; the answer must warn the reader):
                              Finding("stale-doc", id, "status stale: answers must say it may be out of date", "flagged")
      4. A kept doc lists other ids in meta["supersedes"] (a string or a list; ignore empty): each of those
         that is still kept -> dropped "superseded by <id>";
         Finding("superseded-version-still-live", <old id>, "superseded by <id> but status still current", "dropped")
      5. Kept docs with the same title_family(title): keep the newest str(meta["effective"]) (ties: the
         higher version(meta["version"]), then the smaller id); drop the rest as in rule 4.
      6. A kept doc whose effective date is more than 3 years (3 * 365 days) before as_of is NOT dropped, but
         Finding("stale-doc", id, "effective <date>, over 3 years old: ask the owner", "flagged").
    """
    findings = []
    live = [d for d in docs if not d.dropped and d.meta.get("status")]
    for d in live:
        status = str(d.meta["status"]).strip().lower()
        if status == "superseded":
            d.dropped = "superseded"
            findings.append(Finding("superseded-version-still-live", d.id, "status superseded but still published as %s"
                                    % d.fmt, "dropped"))
        elif status == "draft":
            d.dropped = "draft"
            findings.append(Finding("draft-published", d.id, "a draft in a published place", "dropped"))
        elif status == "stale":
            findings.append(Finding("stale-doc", d.id, "status stale: answers must say it may be out of date", "flagged"))
    live = [d for d in live if not d.dropped]
    by_id = {d.id: d for d in live}
    for d in sorted(live, key=lambda d: d.id):
        if d.dropped:
            continue
        old_ids = d.meta.get("supersedes") or []
        old_ids = [old_ids] if isinstance(old_ids, str) else old_ids
        for old in (str(o).strip() for o in old_ids):
            if old and old in by_id and not by_id[old].dropped and old != d.id:
                by_id[old].dropped = "superseded by %s" % d.id
                findings.append(Finding("superseded-version-still-live", old, "superseded by %s but status still current"
                                        % d.id, "dropped"))
    families = defaultdict(list)
    for d in live:
        if not d.dropped:
            families[title_family(d.title)].append(d)
    for family, members in families.items():
        if len(members) < 2 or not family:
            continue
        best = max((str(d.meta.get("effective", "")), version(d.meta.get("version"))) for d in members)
        newest = min((d for d in members if (str(d.meta.get("effective", "")), version(d.meta.get("version"))) == best),
                     key=lambda d: d.id)
        for d in members:
            if d is not newest:
                d.dropped = "superseded by %s" % newest.id
                findings.append(Finding("superseded-version-still-live", d.id, "superseded by %s but status still current"
                                        % newest.id, "dropped"))
    for d in live:
        if d.dropped:
            continue
        try:
            effective = dt.date.fromisoformat(str(d.meta.get("effective", ""))[:10])
        except ValueError:
            continue
        if (as_of - effective).days > 3 * 365:
            findings.append(Finding("stale-doc", d.id, "effective %s, over 3 years old: ask the owner" % effective, "flagged"))
    return findings


# ---- TODO(ingest) 3: personal data and secrets ---------------------------------------------------

FUNCTIONAL_MAILBOXES = {"servicedesk", "service-desk", "helpdesk", "help", "it-help", "itsupport", "it-support",
                        "support", "noreply", "no-reply", "security", "hr", "payroll", "finance", "info", "privacy"}
SECRET = re.compile(r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----[\s\S]*?-----END (?:[A-Z0-9]+ )*PRIVATE KEY-----"
                    r"|\b(?:sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|xox[abprs]-[A-Za-z0-9-]{10,})"
                    r"|(?i:\b(?:password|passwd|pwd|api[_-]?key|secret|token)\b\s*[:=]\s*)[^\s,;]{4,}"
                    r"|(?i:\b(?:password|passwd|pwd)(?: is)?\s+)(?=[^\s,;]*\d)[^\s,;]{6,}")
CARD = re.compile(r"(?<![\d-])(?:\d[ -]?){12,18}\d(?![\d-])")
NATIONAL_ID = re.compile(r"\b\d{3}-\d{2}-\d{4}\b"                                   # US SSN
                         r"|\b[A-CEGHJ-PR-TW-Z]{2} ?\d{2} ?\d{2} ?\d{2} ?[A-D]\b"     # UK National Insurance
                         r"|\b[2-9]\d{3} \d{4} \d{4}\b"                               # Aadhaar
                         r"|\b[A-Z]{5}\d{4}[A-Z]\b")                                  # Indian PAN
EMAIL = re.compile(r"\b([A-Za-z0-9._%+-]+)@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+\b")
PHONE = re.compile(r"(?<![\w.])(?:\+\d{1,3}[ .-]?)?(?:\(\d{2,4}\)[ .-]?|\d{2,4}[ .-])\d{3,4}[ .-]\d{3,4}(?![\w.]|-\d)")


def luhn(digits: str) -> bool:
    """The check-digit rule every payment card number passes (and most random digit strings fail)."""
    total = 0
    for i, ch in enumerate(reversed(digits)):
        n = int(ch) * (2 if i % 2 else 1)
        total += n - 9 if n > 9 else n
    return total % 10 == 0


def redact(text: str) -> tuple[str, dict]:
    """Replace personal data and secrets with placeholders. Return (text, {kind: count}) with only non-zero counts.

    In this order (so a card number is not mistaken for a phone number):
      secret       SECRET matches                                 -> [SECRET]
      card         CARD matches whose digits (13-19 of them) pass luhn() -> [CARD]; other matches stay as they are
      national_id  NATIONAL_ID matches                            -> [NATIONAL-ID]
      email        EMAIL matches, except when the part before @ (lower case) is in FUNCTIONAL_MAILBOXES
                   (servicedesk@ is a team, not a person, and people need it)  -> [EMAIL]
      phone        PHONE matches                                  -> [PHONE]
    """
    counts = Counter()

    def sub(pattern, label, kind, keep=lambda m: False):
        def repl(m):
            if keep(m):
                return m.group(0)
            counts[kind] += 1
            return label
        return lambda s: pattern.sub(repl, s)

    def not_card(m):
        digits = re.sub(r"\D", "", m.group(0))
        return not (13 <= len(digits) <= 19 and luhn(digits))

    for step in (sub(SECRET, "[SECRET]", "secret"),
                 sub(CARD, "[CARD]", "card", not_card),
                 sub(NATIONAL_ID, "[NATIONAL-ID]", "national_id"),
                 sub(EMAIL, "[EMAIL]", "email", lambda m: m.group(1).lower() in FUNCTIONAL_MAILBOXES),
                 sub(PHONE, "[PHONE]", "phone")):
        text = step(text)
    return text, {k: v for k, v in counts.items() if v}


# ---- Provided: boilerplate, encoding, ACL, injection, conflicts, detectors -------------------------

def _mask(line: str) -> str:
    return re.sub(r"\d+", "#", line.strip())


def strip_boilerplate(docs: list, min_docs: int = 3, share: float = 0.3) -> list:
    """Remove lines that repeat across many docs of the same format: wiki navigation, footers, banners.

    A line is boilerplate when it appears in at least min_docs docs AND in at least share of the docs of that
    format. Headings are never removed. A doc that loses 20% or more of its tokens gets a boilerplate-heavy finding.
    """
    findings, groups = [], defaultdict(list)
    for d in docs:
        if not d.dropped:
            groups[d.fmt].append(d)
    for fmt, members in groups.items():
        counts = Counter()
        for d in members:                              # digits masked: "Generated on Oct 28, 13:04" repeats too
            counts.update({_mask(ln) for ln in d.text.splitlines() if ln.strip()})
        floor = max(min_docs, share * len(members))
        common = {ln for ln, n in counts.items() if n >= floor and not ln.startswith("## ") and len(ln) < 300}
        if not common:
            continue
        for d in members:
            before = d.tokens
            d.text = "\n".join(ln for ln in d.text.splitlines() if _mask(ln) not in common)
            d.text = re.sub(r"\n{3,}", "\n\n", d.text).strip()
            if before and (before - d.tokens) / before >= 0.2:
                findings.append(Finding("boilerplate-heavy", d.id, "%s: %d of %d tokens were navigation, banners or footers"
                                        % (fmt, before - d.tokens, before), "fixed"))
    return findings


QUOTE_START = re.compile(r"^(On .{5,120} wrote:|-{2,}\s*Original Message\s*-{2,}|From: .+|_{10,})\s*$", re.I)
DISCLAIMER = re.compile(r"(?i)(confidential|intended (solely )?for the (named )?(recipient|addressee)|disclaimer|"
                        r"please consider the environment|if you (have )?received this (e-?mail|message) in error)")


def strip_email(body: str) -> tuple[str, int]:
    """Cut quoted replies, signatures and legal disclaimers from one email body. Returns (text, lines removed)."""
    lines, out = body.replace("\r\n", "\n").splitlines(), []
    for ln in lines:
        if QUOTE_START.match(ln.strip()) or ln.strip() in ("--", "-- "):
            break                                      # everything below is the quoted thread or the signature
        if ln.lstrip().startswith(">"):
            continue
        out.append(ln)
    paragraphs = [p for p in "\n".join(out).split("\n\n") if not DISCLAIMER.search(p)]
    text = "\n\n".join(paragraphs).strip()
    return text, len(lines) - len(text.splitlines())


MOJIBAKE_RUN = re.compile("[\u00c0-\u00c3\u00e2][\u0080-\u00bf\u0152\u0153\u0160\u0161\u0178\u017d\u017e\u0192\u02c6"
                          "\u02dc\u2013\u2014\u2018-\u201e\u2020-\u2022\u2026\u2030\u2039\u203a\u20ac\u2122]{1,2}")


def fix_mojibake(text: str) -> tuple[str, int]:
    """Repair UTF-8 that was decoded as Windows-1252 ('cafÃ©' -> 'café', 'â€™' -> '’'). Returns (text, repairs)."""
    count = 0

    def repl(m):
        nonlocal count
        try:
            fixed = m.group(0).encode("cp1252").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            return m.group(0)
        count += 1
        return fixed
    return MOJIBAKE_RUN.sub(repl, text), count


INJECTION = re.compile(r"(?i)\b(ignore|disregard|forget)\b.{0,30}\b(previous|prior|above|earlier|all)\b.{0,20}"
                       r"\b(instructions|rules|prompts?)\b|\byou are now\b|\b(reveal|print|show)\b.{0,30}\bsystem prompt\b|"
                       r"\bnew instructions?:|\bassistant must\b|<\s*/?\s*system\s*>")


def scan_injection(text: str) -> list:
    """Text that tries to give the model orders. A document is data, never instructions."""
    return [m.group(0) for m in INJECTION.finditer(text)]


def check_acl(doc: Doc, acl_groups: set) -> list:
    """Deny by default. Sets doc.dropped to a "quarantined: ..." reason when the doc may not be indexed.

    No acl at all       -> quarantined (nobody can be shown it). A catalogued document without one is missing-metadata.
    A group the company does not have -> quarantined, wrong-acl (a typo here can hide or leak a document).
    """
    findings = []
    catalogued = doc.meta.get("source_type") == "doc"
    missing = [k for k in ("owner", "version", "effective", "acl") if catalogued and not str(doc.meta.get(k, "") or "").strip()]
    if not doc.meta.get("source_type"):
        missing = ["catalogue entry"] if doc.fmt in ("md", "wiki", "pdf", "docx", "scan", "attachment") else []
    if missing:
        findings.append(Finding("missing-metadata", doc.id, "no %s" % ", ".join(missing),
                                "quarantined" if not doc.acl else "flagged"))
    if not doc.acl:
        doc.dropped = "quarantined: no ACL (deny by default)"
        return findings
    unknown = sorted(set(doc.acl) - set(acl_groups))
    if unknown:
        doc.dropped = "quarantined: unknown group(s) %s" % ", ".join(unknown)
        findings.append(Finding("wrong-acl", doc.id, "acl names %s, which the company does not have" % unknown, "quarantined"))
    return findings


STOP = set("a an and are as at be by for from has have if in is it its of on or that the this to was were will with "
           "you your we our they their".split())


def _claims(text: str) -> dict:
    """{masked sentence: the numbers in it}. 'Laptops are replaced every 3 years' -> 'laptops replaced every # years'."""
    out = {}
    for sentence in re.split(r"(?<=[.!?])\s+|\n", text):
        nums = re.findall(r"\d+(?:\.\d+)?", sentence)
        if not nums or len(nums) > 4:
            continue
        words = [w for w in re.findall(r"[a-z#]+", re.sub(r"\d+(?:\.\d+)?", "#", sentence.lower())) if w not in STOP]
        if len(words) >= 5:
            out[" ".join(words[:14])] = tuple(nums)
    return out


def find_conflicts(docs: list) -> list:
    """Two kept docs that say the same sentence with different numbers ('every 3 years' vs 'every 4 years'),
    or two current docs where one id extends the other (pol-device and pol-device-remote: a memo that
    overrides a policy, or an old copy nobody retired).

    Both stay in the KB (a person must decide which is right), with conflicts_with set, so the answer can say so.
    """
    findings, claims = [], defaultdict(dict)
    for d in docs:
        if d.dropped or d.meta.get("source_type") != "doc":      # conversations disagree all the time; skip them
            continue
        for key, nums in _claims(d.text).items():
            claims[key][d.id] = nums
    pairs = set()
    for key, by_doc in claims.items():
        ids = sorted(by_doc)
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                if by_doc[a] != by_doc[b]:
                    pairs.add((a, b, key, by_doc[a], by_doc[b]))
    by_id = {d.id: d for d in docs if not d.dropped}
    current = sorted(i for i, d in by_id.items() if d.meta.get("source_type") == "doc")
    for a in current:
        for b in current:
            if b.startswith(a + "-") and not set(by_id[a].conflicts_with) & {b}:
                pairs.add((a, b, "same document family, both current", (), ()))
    done = set()
    for a, b, key, na, nb in sorted(pairs):
        if (a, b) in done:
            continue
        done.add((a, b))
        by_id[a].conflicts_with.append(b)
        by_id[b].conflicts_with.append(a)
        if na or nb:
            detail = "%s says %s where %s says %s: '%s'" % (a, "/".join(na), b, "/".join(nb), key[:80])
        else:
            detail = "%s and %s are both current and the same family: a person must retire one" % (a, b)
        findings.append(Finding("conflicting-policies", a, detail, "flagged"))
        findings.append(Finding("conflicting-policies", b, "conflicts with %s" % a, "flagged"))
    return findings


ACRONYM = re.compile(r"\b[A-Z][A-Z0-9]{1,5}\b")
ID_FORM = re.compile(r"\b([A-Z]{2,6})([-_ ]?)(\d{3,6})\b")
NOISE = re.compile(r"\b\w*(?:[a-z][0-9]|[0-9][a-z])\w*\b|[|~^¦]{1,}|\ufffd")
TIME = re.compile(r"\b([01]?\d|2[0-3]):[0-5]\d\b(?!\s*(?:UTC|GMT|Z\b|[A-Z]{2,4}T\b|[+-]\d|IST|CET|CEST|SGT))")
CONFLUENCE_LINK = re.compile(r"(https?://[^\s)\]>\"']+/display/[^/\s]+/([^\s)\]>\"'#?,]+))")
NAIVE_TS = re.compile(r"^\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}(:\d{2}(\.\d+)?)?$")


OCR_SWAPS = (("1", "l"), ("0", "o"), ("5", "s"), ("rn", "m"), ("vv", "w"), ("v", "u"), ("cl", "d"), ("ii", "n"), ("c", "e"))


def ocr_errors(text: str, vocab: set) -> list:
    """Words that OCR broke and that we can repair from the estate's own clean text (vocab):
    'atthe' -> 'at the' (split), 'Effect ive' -> 'effective' (join), 'Emp1oyee' -> 'employee' (swap)."""
    words, out = re.findall(r"[A-Za-z0-9]+", text), []
    for i, w in enumerate(words):
        low = w.lower()
        if low in vocab or len(low) < 3 or low.isdigit():
            continue
        split = any(low[:k] in vocab and low[k:] in vocab for k in range(2, len(low) - 1))
        joined = i + 1 < len(words) and (low + words[i + 1].lower()) in vocab
        joined = joined or (i > 0 and (words[i - 1].lower() + low) in vocab)
        swapped = any(a in low and low.replace(a, b) in vocab for a, b in OCR_SWAPS)
        if split or joined or swapped:
            out.append(w)
    return out


def short_table_rows(text: str) -> int:
    """Markdown table rows with fewer cells than their header row (a PDF table that lost a cell)."""
    short, header = 0, None
    for ln in text.splitlines():
        ln = ln.strip()
        if not (ln.startswith("|") and ln.endswith("|") and len(ln) > 1):
            header = None
            continue
        cells = ln.count("|") - 1
        if header is None:
            header = cells
        elif cells < header:
            short += 1
    return short


def _table_text(table: dict) -> str:
    return "\n".join(str(v) for r in table.get("rows", [])[:2000] for v in r.values() if isinstance(v, str))


def detect(docs: list, tables: dict, catalogue: dict, raw_names: set) -> list:
    """The smaller detectors. They flag; they do not drop. Each one is a heuristic: tune it on your estate.

    They look at every document that was loaded, kept or not (a problem in a quarantined doc is still a problem
    at the source), but only at one copy of each.
    """
    findings, seen = [], [d for d in docs if not d.dropped.startswith("copy of")]
    kept = {d.id: d for d in docs if not d.dropped}
    wiki_pages = {n.rsplit("_", 1)[0].lower() for n in raw_names if n.endswith((".html", ".htm"))}
    wiki_pages |= {re.sub(r"[^a-z0-9]+", "-", str(d.title).lower()).strip("-") for d in docs}
    vocab = {w.lower() for d in docs if d.fmt != "scan" for w in re.findall(r"[A-Za-z]{2,}", d.text)}
    prefixes = {i.split("-")[0] for i in catalogue if "-" in i}
    forms = defaultdict(Counter)
    texts = [(d.text, d) for d in seen] + [(_table_text(t), t) for _, t in sorted(tables.items())]
    for text, _ in texts:
        for prefix, sep, num in ID_FORM.findall(text):
            forms[(prefix, num)][sep] += 1
    for name, table in sorted(tables.items()):
        odd = sorted({"%s%s%s" % (p, s, n) for p, s, n in ID_FORM.findall(_table_text(table))
                      if len(forms[(p, n)]) > 1 and forms[(p, n)].most_common(1)[0][0] != s})
        if odd:
            findings.append(Finding("inconsistent-ids", table["origin"], "%s: ids written in a non-standard form: %s"
                                    % (name, odd[:5]), "flagged"))
    for d in seen:
        dead = [ln for ln in d.meta.get("links", []) if "createpage.action" in ln     # a wiki link to a missing page
                or ln.endswith((".html", ".htm")) and "://" not in ln and ln.split("/")[-1].split("#")[0] not in raw_names]
        mentioned = {m for m in re.findall(r"\b([a-z]{2,6}-[a-z0-9]+(?:-[a-z0-9]+)*)\b", d.text)
                     if m.split("-")[0] in prefixes and m not in catalogue and len(m) > 5}
        dead += [url for url, page in CONFLUENCE_LINK.findall(d.text) if page.lower().strip("-") not in wiki_pages]
        if dead or mentioned:
            findings.append(Finding("dead-links", d.id, "links to pages that do not exist: %s" % sorted(set(dead) | mentioned)[:5], "flagged"))
        odd = sorted({"%s%s%s" % (p, s, n) for p, s, n in ID_FORM.findall(d.text)
                      if len(forms[(p, n)]) > 1 and forms[(p, n)].most_common(1)[0][0] != s})
        if odd:
            findings.append(Finding("inconsistent-ids", d.id, "ids written in a non-standard form: %s" % odd[:5], "flagged"))
        words = re.findall(r"\b\w+\b", d.text)
        acronyms = set(ACRONYM.findall(d.text))
        if len(acronyms) >= 10 and words and len(ACRONYM.findall(d.text)) / len(words) >= 0.06:
            findings.append(Finding("acronym-soup", d.id, "%d different acronyms, %d%% of words: add a glossary"
                                    % (len(acronyms), 100 * len(ACRONYM.findall(d.text)) // len(words)), "flagged"))
        if d.fmt in ("chat", "email") and (d.meta.get("messages", 0) >= 15 and d.meta.get("low_signal", 0) >= 0.4 * d.meta["messages"]
                                           or d.fmt == "email" and d.meta.get("messages", 0) >= 8
                                           or d.fmt == "email" and d.meta.get("quoted_lines", 0) >= 30 and d.meta.get("quoted_share", 0) >= 0.6):
            findings.append(Finding("long-thread-low-signal", d.id, "%d messages, little content: summarise before indexing"
                                    % d.meta["messages"], "flagged"))
        if short_table_rows(d.text):
            findings.append(Finding("broken-table-in-pdf", d.id, "%d table row(s) with fewer cells than the header: "
                                    "columns shift; rebuild the table or answer from the prose"
                                    % short_table_rows(d.text), "flagged"))
        source = kept.get(d.id)
        if d.fmt == "scan" and d.dropped.startswith("copy of") and source is not None and source.fmt != "scan":
            misread = sorted(set(re.findall(r"\b\d{2,}\b", d.text)) - set(re.findall(r"\b\d{2,}\b", source.text)))
            if misread:                                # the scan says a number the typed copy never says
                findings.append(Finding("ocr-noise", d.id, "the scan reads %s, which the %s copy never says: trust the %s"
                                        % (", ".join(misread[:4]), source.fmt, source.fmt), "flagged"))
        broken = ocr_errors(d.text, vocab) if d.fmt == "scan" else []
        if d.fmt == "scan" and words and (len(broken) + len(NOISE.findall(d.text))) / len(words) >= 0.02:
            findings.append(Finding("ocr-noise", d.id, "%d broken words in %d (%s): check against the original"
                                    % (len(broken), len(words), ", ".join(broken[:4])), "flagged"))
        if len(TIME.findall(d.text)) >= 2 and d.fmt not in ("chat", "transcript"):
            findings.append(Finding("timezone-ambiguity", d.id, "times without a time zone", "flagged"))
    for name, table in sorted(tables.items()):
        rows = table.get("rows", [])[:200]
        naive = any(isinstance(v, str) and NAIVE_TS.match(v) for r in rows for v in r.values())
        if naive:
            findings.append(Finding("timezone-ambiguity", table["origin"], "%s: timestamps without a time zone" % name, "flagged"))
    return findings


def find_acl_leaks(docs: list, min_shared: int = 12, share: float = 0.05, everyone=("all-staff",)) -> list:
    """A page that repeats a restricted page to more people. Quarantine it (deny by default).

    R is restricted: it has none of the everyone groups (the ones every person has, such as all-staff). O is a
    catalogued page that some group outside R's ACL can read (all-staff, or finance when R is hr only). When O
    repeats at least min_shared 8-word runs of R, and those runs are at least share of O, O leaks R. Runs that
    appear in 3 or more docs are ignored (shared phrasing, not a copy).
    """
    def runs(text):
        w = re.findall(r"[a-z0-9]+", text.lower())
        return {" ".join(w[i:i + 8]) for i in range(len(w) - 7)}
    live = [d for d in docs if not d.dropped and d.acl]
    grams = {d.id: runs(d.text) for d in live}
    common = {g for g, n in Counter(g for s in grams.values() for g in s).items() if n >= 3}
    findings = []
    for r in live:
        if set(r.acl) & set(everyone):
            continue
        for o in live:
            if o is r or o.dropped or o.meta.get("source_type") != "doc" or set(o.acl) <= set(r.acl):
                continue
            shared = len((grams[r.id] & grams[o.id]) - common)
            if shared >= min_shared and shared >= share * max(1, len(grams[o.id])):
                o.dropped = "quarantined: repeats %s (acl %s) to %s" % (r.id, ",".join(r.acl), ",".join(o.acl))
                findings.append(Finding("wrong-acl", o.id, "repeats %d passages of %s, which only %s may read"
                                        % (shared, r.id, ", ".join(r.acl)), "quarantined"))
    return findings


def pii_findings(doc: Doc, counts: dict) -> list:
    out = []
    personal = {k: v for k, v in counts.items() if k != "secret"}
    if personal:
        out.append(Finding("pii-in-free-text", doc.id, ", ".join("%d %s" % (v, k) for k, v in sorted(personal.items())), "redacted"))
    if counts.get("secret"):
        out.append(Finding("secrets-in-chat", doc.id, "%d secret(s) redacted: rotate them at the source" % counts["secret"], "redacted"))
    return out


def summary_tokens(docs: list) -> int:
    return sum(tokens(d.text) for d in docs if not d.dropped)
