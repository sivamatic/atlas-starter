"""A small Markdown reader for estate documents: headings, paragraphs, lists, tables, code, quotes, rules.

It returns blocks that every renderer (wiki, PDF, scan, DOCX) lays out its own way.
"""
from __future__ import annotations

import html
import re

LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
BOLD = re.compile(r"\*\*(.+?)\*\*|__(.+?)__")
ITAL = re.compile(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])|(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])")
CODE = re.compile(r"`([^`]+)`")


def parse(text: str) -> list:
    """-> list of blocks: ("h", level, text) ("p", text) ("ul", [items]) ("ol", [items])
    ("table", header, rows) ("code", text) ("quote", text) ("hr",)"""
    lines = text.replace("\r\n", "\n").split("\n")
    blocks, i = [], 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        if s.startswith("```"):
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                buf.append(lines[j])
                j += 1
            blocks.append(("code", "\n".join(buf)))
            i = j + 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            blocks.append(("h", len(m.group(1)), m.group(2).strip().rstrip("#").strip()))
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
            blocks.append(("hr",))
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [_cells(r) for r in rows]
            cells = [c for c in cells if not all(re.fullmatch(r":?-+:?", x.strip()) for x in c)]
            if cells:
                blocks.append(("table", cells[0], cells[1:]))
            continue
        if s.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            blocks.append(("quote", " ".join(buf)))
            continue
        if re.match(r"^[-*+]\s+", s):
            items = []
            while i < len(lines) and (re.match(r"^\s*[-*+]\s+", lines[i]) or
                                      (lines[i].startswith("  ") and lines[i].strip() and items)):
                t = lines[i].strip()
                if re.match(r"^[-*+]\s+", t):
                    items.append(re.sub(r"^[-*+]\s+", "", t))
                else:
                    items[-1] += " " + t
                i += 1
            blocks.append(("ul", items))
            continue
        if re.match(r"^\d+[.)]\s+", s):
            items = []
            while i < len(lines) and (re.match(r"^\s*\d+[.)]\s+", lines[i]) or
                                      (lines[i].startswith("  ") and lines[i].strip() and items)):
                t = lines[i].strip()
                if re.match(r"^\d+[.)]\s+", t):
                    items.append(re.sub(r"^\d+[.)]\s+", "", t))
                else:
                    items[-1] += " " + t
                i += 1
            blocks.append(("ol", items))
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not _starts_block(lines[i]):
            buf.append(lines[i].strip())
            i += 1
        blocks.append(("p", " ".join(buf)))
    return blocks


def _starts_block(line: str) -> bool:
    s = line.strip()
    return bool(re.match(r"^(#{1,6}\s|```|\||>|[-*+]\s|\d+[.)]\s|(-{3,}|\*{3,})$)", s))


def _cells(row: str) -> list:
    r = row.strip()
    if r.startswith("|"):
        r = r[1:]
    if r.endswith("|"):
        r = r[:-1]
    return [c.strip() for c in r.split("|")]


def plain(text: str) -> str:
    """Inline markdown -> plain text (links keep their text)."""
    t = LINK.sub(lambda m: m.group(1), text)
    t = BOLD.sub(lambda m: m.group(1) or m.group(2), t)
    t = ITAL.sub(lambda m: m.group(1) or m.group(2), t)
    t = CODE.sub(lambda m: m.group(1), t)
    return t


def to_html(text: str, link_map=None) -> str:
    """Inline markdown -> HTML. link_map(url) may rewrite internal links (doc ids) to export file names."""
    out = []
    pos = 0
    for m in LINK.finditer(text):
        out.append(_inline_html(text[pos:m.start()]))
        url = m.group(2)
        if link_map:
            url = link_map(url)
        out.append('<a href="%s">%s</a>' % (html.escape(url, quote=True), _inline_html(m.group(1))))
        pos = m.end()
    out.append(_inline_html(text[pos:]))
    return "".join(out)


def _inline_html(t: str) -> str:
    t = html.escape(t, quote=False)
    t = BOLD.sub(lambda m: "<strong>%s</strong>" % (m.group(1) or m.group(2)), t)
    t = ITAL.sub(lambda m: "<em>%s</em>" % (m.group(1) or m.group(2)), t)
    t = CODE.sub(lambda m: "<code>%s</code>" % m.group(1), t)
    return t


def runs(text: str) -> list:
    """Inline markdown -> [(text, bold, italic, code)] for DOCX/PDF."""
    t = LINK.sub(lambda m: "%s (%s)" % (m.group(1), m.group(2)) if m.group(2).startswith("http") else m.group(1),
                 text)
    out = []
    pattern = re.compile(r"\*\*(.+?)\*\*|`([^`]+)`|(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])")
    pos = 0
    for m in pattern.finditer(t):
        if m.start() > pos:
            out.append((t[pos:m.start()], False, False, False))
        if m.group(1):
            out.append((m.group(1), True, False, False))
        elif m.group(2):
            out.append((m.group(2), False, False, True))
        else:
            out.append((m.group(3), False, True, False))
        pos = m.end()
    if pos < len(t):
        out.append((t[pos:], False, False, False))
    return out


def blocks_to_text(blocks: list, title: str = "") -> str:
    """Plain-text rendering used for OCR replay, e-mail bodies and token counts."""
    out = [title, ""] if title else []
    for b in blocks:
        k = b[0]
        if k == "h":
            out += [plain(b[2]), ""]
        elif k == "p":
            out += [plain(b[1]), ""]
        elif k in ("ul", "ol"):
            for n, it in enumerate(b[1], 1):
                out.append(("%d. " % n if k == "ol" else "- ") + plain(it))
            out.append("")
        elif k == "table":
            rows = [b[1]] + b[2]
            widths = [max(len(plain(r[c])) if c < len(r) else 0 for r in rows) for c in range(len(b[1]))]
            for r in rows:
                out.append("  ".join(plain(r[c] if c < len(r) else "").ljust(widths[c])
                                     for c in range(len(widths))).rstrip())
            out.append("")
        elif k == "code":
            out += [b[1], ""]
        elif k == "quote":
            out += [plain(b[1]), ""]
        elif k == "hr":
            out += ["", ""]
    return "\n".join(out).strip() + "\n"
