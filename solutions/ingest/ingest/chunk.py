"""Chunking: cut each document into pieces that fit a token budget, without cutting ideas in half.

Atlas retrieves one "## " section at a time (atlas/kb.py). A section that is too long wastes prompt tokens
and buries the one sentence that answers the question; one that is too short loses its context.
So ingest rewrites every document as "## " sections of at most max_tokens each:
  - a short section stays as it is;
  - a long one is packed from whole paragraphs, then whole lines, then whole sentences, and only as a
    last resort cut between words;
  - each piece keeps its heading ("Workaround (part 2 of 3)"), so it still makes sense on its own.
"""
import re

from .model import tokens


def sections(text: str) -> list:
    """[(heading, body)] split at "## " lines. Text before the first heading is "Overview"."""
    parts = re.split(r"^## +(.+?)\s*$", text.replace("\r\n", "\n"), flags=re.M)
    out = [("Overview", parts[0])] + [(h.strip(), b) for h, b in zip(parts[1::2], parts[2::2])]
    return [(h, b.strip()) for h, b in out if b.strip()]


def units(body: str, max_tokens: int) -> list:
    """Split body into pieces that each fit max_tokens: paragraphs, then lines, then sentences, then words."""
    out = []
    for para in re.split(r"\n\s*\n", body):
        para = para.strip()
        if not para:
            continue
        if tokens(para) <= max_tokens:
            out.append(para)
            continue
        for line in para.splitlines():
            line = line.strip()
            if not line:
                continue
            if tokens(line) <= max_tokens:
                out.append(line)
                continue
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                if tokens(sentence) <= max_tokens:
                    out.append(sentence)
                    continue
                piece = ""
                for word in sentence.split():
                    if piece and tokens(piece + " " + word) > max_tokens:
                        out.append(piece)
                        piece = word
                    else:
                        piece = (piece + " " + word).strip()
                if piece:
                    out.append(piece)
    return out


def chunk(text: str, max_tokens: int = 350) -> list:
    """Return [(heading, body)]: every body fits max_tokens (tokens() from model.py), no body is empty.

    1. sections(text) gives the "## " sections.
    2. A section whose body fits max_tokens is one chunk with its own heading.
    3. A longer one: take units(body, max_tokens) and pack them greedily, in order, joining with "\\n\\n",
       starting a new piece when adding the next unit would go over max_tokens.
       With n pieces, the headings are "<heading> (part 1 of n)" ... "<heading> (part n of n)".
    4. Headings must be unique in the document (they become chunk ids): when a heading is used again,
       add " (2)", " (3)", ... to the later ones. Compare them as kb.slug() would: lower case, and every run
       of other characters as one "-".
    """
    out, used = [], {}
    for heading, body in sections(text):
        if tokens(body) <= max_tokens:
            pieces = [body]
        else:
            pieces, current = [], ""
            for u in units(body, max_tokens):
                joined = (current + "\n\n" + u) if current else u
                if current and tokens(joined) > max_tokens:
                    pieces.append(current)
                    current = u
                else:
                    current = joined
            if current:
                pieces.append(current)
        for i, piece in enumerate(pieces, 1):
            title = heading if len(pieces) == 1 else "%s (part %d of %d)" % (heading, i, len(pieces))
            key = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")     # what kb.slug() makes of it
            used[key] = used.get(key, 0) + 1
            if used[key] > 1:
                title = "%s (%d)" % (title, used[key])
            out.append((title, piece))
    return out
