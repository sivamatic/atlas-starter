"""Determinism and text utilities shared by the renderers."""
from __future__ import annotations

import datetime as dt
import hashlib
import io
import re
import zipfile

FIXED_ZIP_TIME = (2026, 1, 1, 0, 0, 0)

_LATIN1_MAP = {
    "\u2018": "'", "\u2019": "'", "\u201a": ",", "\u201c": '"', "\u201d": '"', "\u201e": '"', "\u2013": "-",
    "\u2014": "-", "\u2026": "...", "\u2022": "-", "\u00a0": " ", "\u2192": "->", "\u2190": "<-", "\u2264": "<=",
    "\u2265": ">=", "\u2260": "!=", "\u2248": "~", "\u2212": "-", "\u2713": "[x]", "\u2714": "[x]", "\u2717": "[ ]",
    "\u2610": "[ ]", "\u2611": "[x]", "\u20ac": "EUR", "\u20b9": "INR", "\u2122": "(TM)", "\u2009": " ",
    "\u200b": "", "\u2011": "-", "\u00b7": "-", "\u25cf": "-", "\u25aa": "-", "\u2032": "'", "\u2033": '"',
    "\u2191": "^", "\u2193": "v", "\u2194": "<->", "\u21d2": "=>", "\u00d7": "x", "\u2003": " ", "\u2002": " ",
    "\u26a0": "!", "\ufe0f": "", "\u2705": "[x]", "\u274c": "[x]",
}


def latin1(text: str) -> str:
    """Text that the PDF core fonts can draw: map common Unicode punctuation, replace the rest with '?'."""
    out = []
    for ch in text:
        if ch in _LATIN1_MAP:
            out.append(_LATIN1_MAP[ch])
        elif ord(ch) < 256:
            out.append(ch)
        else:
            out.append("?")
    return "".join(out)


def mojibake(text: str) -> str:
    """UTF-8 bytes read as Windows-1252: 'café – 5 €' -> 'cafÃ© â€“ 5 â‚¬' (the classic broken export)."""
    try:
        return text.encode("utf-8").decode("cp1252", errors="replace")
    except UnicodeError:
        return text


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def zip_time(d: dt.date | dt.datetime | None) -> tuple:
    if d is None:
        return FIXED_ZIP_TIME
    if isinstance(d, dt.datetime):
        return (max(1980, d.year), d.month, d.day, d.hour, d.minute, d.second - d.second % 2)
    return (max(1980, d.year), d.month, d.day, 9, 0, 0)


def write_zip(members: list, when=None) -> bytes:
    """members: [(name, bytes|str)] -> zip bytes with fixed dates and attributes (byte-identical every run)."""
    buf = io.BytesIO()
    t = zip_time(when)
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in members:
            if isinstance(data, str):
                data = data.encode("utf-8")
            info = zipfile.ZipInfo(name, date_time=t)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            info.create_system = 0
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=6)
    return buf.getvalue()


_CORE_TIME = re.compile(rb"(<dcterms:(?:created|modified)[^>]*>)[^<]*(</dcterms:(?:created|modified)>)")


def normalize_zip(data: bytes, when=None) -> bytes:
    """Re-pack an Office zip (from openpyxl) with fixed entry dates and fixed docProps timestamps."""
    stamp = (when.isoformat() if isinstance(when, dt.datetime) else
             ("%sT09:00:00Z" % when.isoformat()) if isinstance(when, dt.date) else "2026-01-01T00:00:00Z")
    if isinstance(when, dt.datetime):
        stamp = when.strftime("%Y-%m-%dT%H:%M:%SZ")
    src = zipfile.ZipFile(io.BytesIO(data))
    members = []
    for info in src.infolist():
        body = src.read(info.filename)
        if info.filename == "docProps/core.xml":
            body = _CORE_TIME.sub(lambda m: m.group(1) + stamp.encode() + m.group(2), body)
        members.append((info.filename, body))
    return write_zip(members, when)


def slugify(text: str, sep: str = "-", limit: int = 60) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", sep, text).strip(sep)
    return s[:limit].rstrip(sep) or "untitled"
