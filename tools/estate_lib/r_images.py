"""Image renderers: scanned PDF pages (with skew, noise, rotation) and filled-in paper forms (PNG).

Every image is made from a seeded random.Random, so the bytes are the same on every build. Each image also gets
an "OCR replay" text: the text an OCR engine would plausibly return for it, with realistic recognition errors.
"""
from __future__ import annotations

import datetime as dt
import io
import random

from fpdf import FPDF
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from . import md
from .det import latin1

_FONTS = {}


def font(size: int) -> ImageFont.FreeTypeFont:
    size = max(6, int(size))
    if size not in _FONTS:
        _FONTS[size] = ImageFont.load_default(size=size)
    return _FONTS[size]


# ---------------------------------------------------------------- OCR error model

_CONFUSE = [("rn", "m"), ("m", "rn"), ("cl", "d"), ("d", "cl"), ("l", "1"), ("1", "l"), ("I", "l"), ("O", "0"),
            ("0", "O"), ("e", "c"), ("c", "e"), ("h", "b"), ("S", "5"), ("5", "S"), ("B", "8"), ("8", "B"),
            ("u", "v"), ("w", "vv"), ("g", "q"), ("a", "o"), ("t", "f"), ("i", "l"), ("Z", "2"), ("€", "C"),
            (".", ","), (",", "."), (":", ";"), ("-", "~"), ("fi", "f"), ("ri", "n"), ("H", "II"), ("y", "v")]


def ocr_corrupt(rng: random.Random, line: str, rate: float) -> str:
    """Apply OCR-style errors to one line. rate ~ chance per word of a character confusion."""
    if not line.strip() or rate <= 0:
        return line
    words = line.split(" ")
    out = []
    for w in words:
        if w and rng.random() < rate:
            for _ in range(3):
                a, b = _CONFUSE[rng.randrange(len(_CONFUSE))]
                if a in w:
                    i = w.find(a)
                    w = w[:i] + b + w[i + len(a):]
                    break
        if w and rng.random() < rate * 0.15:
            j = rng.randrange(len(w))
            w = w[:j] + " " + w[j:]           # space inserted inside a word
        out.append(w)
    s = ""
    for i, w in enumerate(out):
        if i and not (rng.random() < rate * 0.25):
            s += " "
        s += w                                 # sometimes two words run together
    if rng.random() < rate * 0.1:
        s = s.replace("  ", " ")
    return s


def ocr_garbage(rng: random.Random, line: str) -> str:
    """What OCR returns for an upside-down or sideways line: shapes, not words."""
    pool = "Il1|!i:;.,'`~-_=^aeouns0OoQ"
    return "".join(c if c == " " else pool[rng.randrange(len(pool))] for c in line[: max(4, len(line) * 3 // 4)])


# ---------------------------------------------------------------- page layout (shared by image and replay)

def _wrap(text: str, f, width: float) -> list:
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if f.getlength(trial) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def layout_doc(doc, est, scale: float) -> list:
    """-> pages; each page is a list of ("text"|"bold"|"table", payload) items with y positions."""
    W, H = int(1275 * scale), int(1650 * scale)
    margin = int(120 * scale)
    body, small, head = font(21 * scale), font(18 * scale), font(28 * scale)
    lh = int(30 * scale)
    width = W - 2 * margin
    items = [("bold", doc.title, head, int(40 * scale)),
             ("text", "%s   Version %s   Effective %s" % (doc.id, doc.fm.get("version", ""),
                                                          doc.effective.isoformat()), small, lh),
             ("gap", "", None, lh)]
    for b in md.parse(doc.body):
        k = b[0]
        if k == "h":
            items.append(("gap", "", None, lh // 2))
            for ln in _wrap(md.plain(b[2]), head, width):
                items.append(("bold", ln, font(24 * scale), int(36 * scale)))
        elif k in ("p", "quote"):
            for ln in _wrap(md.plain(b[1]), body, width):
                items.append(("text", ln, body, lh))
            items.append(("gap", "", None, lh // 2))
        elif k in ("ul", "ol"):
            for n, it in enumerate(b[1], 1):
                mark = "%d. " % n if k == "ol" else "-  "
                for j, ln in enumerate(_wrap(md.plain(it), body, width - int(40 * scale))):
                    items.append(("text", (mark if j == 0 else "    ") + ln, body, lh))
            items.append(("gap", "", None, lh // 2))
        elif k == "table":
            ncol = max(1, len(b[1]))
            rows = [b[1]] + b[2]
            for r_i, row in enumerate(rows):
                cells = [md.plain(row[c]) if c < len(row) else "" for c in range(ncol)]
                col_w = width / ncol
                wrapped = [_wrap(c, small, col_w - 12 * scale) for c in cells]
                n = max(len(w) for w in wrapped)
                items.append(("row", (wrapped, r_i == 0, ncol), small, int(26 * scale) * n + int(10 * scale)))
            items.append(("gap", "", None, lh // 2))
        elif k == "code":
            for ln in b[1].split("\n"):
                items.append(("text", ln, small, int(26 * scale)))
            items.append(("gap", "", None, lh // 2))
    pages, cur, y = [], [], int(150 * scale)
    bottom = H - int(150 * scale)
    for it in items:
        if y + it[3] > bottom and cur:
            pages.append(cur)
            cur, y = [], int(150 * scale)
        cur.append((it, y))
        y += it[3]
    if cur:
        pages.append(cur)
    return pages


def _page_text(page) -> list:
    lines = []
    for (kind, payload, _f, _h), _y in page:
        if kind in ("text", "bold"):
            lines.append(payload)
        elif kind == "row":
            wrapped, _hdr, ncol = payload
            for i in range(max(len(w) for w in wrapped)):
                lines.append("  ".join(w[i] if i < len(w) else "" for w in wrapped).rstrip())
        elif kind == "gap":
            lines.append("")
    return lines


def _draw_page(page, est, doc, pno, npages, scale) -> Image.Image:
    W, H = int(1275 * scale), int(1650 * scale)
    margin = int(120 * scale)
    img = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(img)
    hf = font(16 * scale)
    d.text((margin, int(60 * scale)), latin1(est.company.upper()), font=hf, fill=40)
    d.text((W - margin - hf.getlength(doc.id), int(60 * scale)), doc.id, font=hf, fill=40)
    d.line((margin, int(95 * scale), W - margin, int(95 * scale)), fill=90, width=max(1, int(2 * scale)))
    foot = "Page %d of %d" % (pno, npages)
    d.text((W - margin - hf.getlength(foot), H - int(90 * scale)), foot, font=hf, fill=40)
    for (kind, payload, f, h), y in page:
        if kind == "text":
            d.text((margin, y), payload, font=f, fill=15)
        elif kind == "bold":
            d.text((margin, y), payload, font=f, fill=10, stroke_width=1, stroke_fill=10)
        elif kind == "row":
            wrapped, hdr, ncol = payload
            col_w = (W - 2 * margin) / ncol
            d.rectangle((margin, y, W - margin, y + h), outline=60, width=max(1, int(2 * scale)))
            for c in range(1, ncol):
                x = margin + c * col_w
                d.line((x, y, x, y + h), fill=60, width=max(1, int(2 * scale)))
            for c, lines in enumerate(wrapped):
                for i, ln in enumerate(lines):
                    d.text((margin + c * col_w + 6 * scale, y + 5 * scale + i * 26 * scale), ln, font=f, fill=15,
                           stroke_width=1 if hdr else 0, stroke_fill=15)
    return img


def degrade(img: Image.Image, rng: random.Random, level: float, angle: float, scale: float,
            punch: bool = True) -> Image.Image:
    """Make a clean page look scanned: grey paper, speckle, blur, edge shadow, punch holes, skew."""
    W, H = img.size
    paper = 255 - int(8 + 10 * level)
    img = img.point(lambda v: int(v * (paper - 20) / 255) + 20)
    if level > 0.5:
        img = img.point(lambda v: min(255, int(v * 0.75 + 70)))     # faded toner, low contrast
    noise = Image.frombytes("L", (W, H), rng.randbytes(W * H))
    cut = 255 - int(1 + 3 * level)
    speckle = noise.point(lambda v: 30 if v >= cut else 255)
    img = ImageChops.darker(img, speckle)
    d = ImageDraw.Draw(img)
    edge = int(18 * scale)
    for i in range(edge):
        shade = int(60 + (paper - 60) * i / edge)
        d.line((i, 0, i, H), fill=shade)
    if punch:
        for py in (0.25, 0.75):
            cx, cy, r = int(45 * scale), int(H * py), int(16 * scale)
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=35)
    img = img.filter(ImageFilter.GaussianBlur(0.5 + 0.6 * level))
    if angle:
        img = img.rotate(angle, resample=Image.Resampling.BICUBIC, expand=abs(angle) >= 45, fillcolor=paper)
    return img


def render_scan(doc, est, rng: random.Random, scale: float = 1.0, max_pages: int | None = None):
    """-> (pdf bytes, ocr replay text, page count)."""
    kinds = est.defect_kinds(doc.defects)
    heavy = "ocr-noise" in kinds
    rotated = "rotated-scan" in kinds
    level = 0.75 if heavy else 0.3
    pages = layout_doc(doc, est, scale)
    if max_pages:
        pages = pages[:max_pages]
    rotate_page = rng.randrange(len(pages)) if rotated else -1
    rotate_by = rng.choice((90, 180, 270)) if rotated else 0
    pdf = FPDF(unit="pt", format="letter")
    when = dt.datetime.combine(max(doc.effective, est.as_of - dt.timedelta(days=400)), dt.time(14, 3),
                               tzinfo=dt.timezone.utc)
    pdf.set_creation_date(when)
    pdf.set_creator("Scan to PDF")
    pdf.set_producer("MFP Scan Engine 3.1")
    pdf.set_auto_page_break(False)
    replay = []
    for i, page in enumerate(pages, 1):
        img = _draw_page(page, est, doc, i, len(pages), scale)
        skew = round(rng.uniform(-1.6, 1.6) * (1.5 if heavy else 1.0), 2)
        angle = rotate_by if i - 1 == rotate_page else skew
        img = degrade(img, rng, level, angle, scale)
        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=58 if heavy else 68, optimize=False)
        w_pt, h_pt = img.size[0] * 72 / 150 / scale, img.size[1] * 72 / 150 / scale
        pdf.add_page(format=(w_pt, h_pt))
        pdf.image(io.BytesIO(buf.getvalue()), x=0, y=0, w=w_pt, h=h_pt)
        lines = [est.company.upper() + "   " + doc.id] + _page_text(page) + ["Page %d of %d" % (i, len(pages))]
        if angle in (90, 180, 270):
            text = "\n".join(ocr_garbage(rng, ln) for ln in lines if ln.strip())
        else:
            rate = (0.09 if heavy else 0.025) + abs(skew) * 0.01
            text = "\n".join(ocr_corrupt(rng, ln, rate) for ln in lines)
            if rng.random() < 0.5:
                text = rng.choice(("'  .", ", -", "|", "~ ' ,")) + "\n" + text
        replay.append(text.rstrip() + "\n")
    return bytes(pdf.output()), "\f".join(replay), len(pages)


# ---------------------------------------------------------------- paper forms (PNG)

def _quirks(spec_quirks, inst: dict) -> dict:
    q = {}
    for src in (spec_quirks, inst.get("_quirks") or inst.get("quirks")):
        if isinstance(src, dict):
            q.update(src)
        elif isinstance(src, (list, tuple)):
            for item in src:
                if isinstance(item, dict):
                    q.update(item)
                else:
                    q[str(item)] = True
        elif isinstance(src, str):
            q[src] = True
    return q


def _field_specs(template: dict) -> list:
    out = []
    for f in template.get("fields") or []:
        if isinstance(f, dict):
            name = str(f.get("name") or f.get("label"))
            out.append({"name": name, "label": str(f.get("label") or name.replace("_", " ").title()),
                        "type": str(f.get("type") or "text"), "columns": f.get("columns") or []})
        else:
            out.append({"name": str(f), "label": str(f).replace("_", " ").title(), "type": "text", "columns": []})
    return out


def _hand(img, xy, text, size, rng, ink, slant=0.22):
    """Handwriting-ish text: per-letter jitter, varying size, slanted, in pen-coloured ink."""
    if not text:
        return
    f = font(size)
    w = int(f.getlength(text) + size * 2)
    h = int(size * 2)
    mode = img.mode
    layer = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(layer)
    x = size * 0.5
    for ch in text:
        fs = font(size + rng.randrange(-2, 3))
        d.text((x, size * 1.35 + rng.uniform(-0.08, 0.08) * size), ch, font=fs, fill=255, anchor="ls")
        x += fs.getlength(ch) * rng.uniform(0.92, 1.1)
    layer = layer.transform(layer.size, Image.Transform.AFFINE, (1, slant, -slant * h * 0.5, 0, 1, 0),
                            resample=Image.Resampling.BILINEAR)
    color = Image.new(mode, layer.size, ink)
    img.paste(color, (int(xy[0]), int(xy[1] - size * 0.4)), layer)


def render_form(form: dict, inst: dict, est, rng: random.Random, scale: float = 1.0, number: int = 1):
    """-> (png bytes, ocr replay text). The form is drawn typed or handwritten, then 'scanned'."""
    template = form.get("template") or {}
    q = _quirks(form.get("quirks"), inst)
    fields = _field_specs(template)
    stamp = q.get("stamp")
    mode = "RGB" if stamp else "L"
    W, H = int(1240 * scale), int(1754 * scale)
    white = (255, 255, 255) if mode == "RGB" else 255
    black = (20, 20, 20) if mode == "RGB" else 20
    grey = (120, 120, 120) if mode == "RGB" else 120
    ink = (25, 45, 140) if mode == "RGB" else 45
    img = Image.new(mode, (W, H), white)
    d = ImageDraw.Draw(img)
    m = int(80 * scale)
    title = str(template.get("title") or form.get("id"))
    code = str(template.get("code") or form.get("id")).upper()
    d.rectangle((m, m, W - m, m + int(110 * scale)), outline=black, width=max(1, int(3 * scale)))
    d.text((m + 20 * scale, m + 18 * scale), latin1(est.company), font=font(22 * scale), fill=black)
    d.text((m + 20 * scale, m + 52 * scale), latin1(title), font=font(34 * scale), fill=black, stroke_width=1,
           stroke_fill=black)
    d.text((W - m - font(18 * scale).getlength(code) - 20 * scale, m + 20 * scale), code, font=font(18 * scale),
           fill=black)
    hand = bool(q.get("handwriting") or q.get("handwritten"))
    hand_size = int(rng.randrange(26, 33) * scale)
    replay = [est.company, title, code]
    y = m + int(150 * scale)
    col_w = (W - 2 * m) / 2
    col = 0
    for f in fields:
        val = inst.get(f["name"], inst.get(f["label"], ""))
        wide = f["type"] in ("multiline", "table", "signature") or len(str(val)) > 34
        if wide and col == 1:
            col, y = 0, y + int(100 * scale)
        x0 = m + col * col_w
        w = (W - 2 * m) if wide else col_w - 20 * scale
        d.text((x0, y), latin1(f["label"]).upper(), font=font(15 * scale), fill=grey)
        if f["type"] == "checkbox":
            box = int(30 * scale)
            d.rectangle((x0, y + 26 * scale, x0 + box, y + 26 * scale + box), outline=black, width=2)
            if _truthy(val):
                _hand(img, (x0 + 2 * scale, y + 26 * scale), "X", int(30 * scale), rng, ink, 0.1)
            replay.append("%s %s" % ("[X]" if _truthy(val) else "[ ]", f["label"]))
            h = int(80 * scale)
        elif f["type"] == "table":
            rows = val if isinstance(val, list) else []
            cols = [str(c) for c in f["columns"]] or (list(rows[0].keys()) if rows and isinstance(rows[0], dict)
                                                       else ["Item", "Qty", "Amount"])
            row_h = int(42 * scale)
            n = max(len(rows), 3) + 1
            top = y + 26 * scale
            d.rectangle((x0, top, x0 + w, top + n * row_h), outline=black, width=2)
            cw = w / len(cols)
            for c in range(1, len(cols)):
                d.line((x0 + c * cw, top, x0 + c * cw, top + n * row_h), fill=black, width=1)
            for r in range(1, n):
                d.line((x0, top + r * row_h, x0 + w, top + r * row_h), fill=black, width=1)
            for c, name in enumerate(cols):
                d.text((x0 + c * cw + 8 * scale, top + 8 * scale), latin1(name), font=font(17 * scale), fill=black)
            replay.append(f["label"])
            replay.append("  ".join(cols))
            for r, row in enumerate(rows, 1):
                cells = [str(row.get(c, "")) if isinstance(row, dict) else str(row[i] if i < len(row) else "")
                         for i, c in enumerate(cols)]
                for c, txt in enumerate(cells):
                    pos = (x0 + c * cw + 8 * scale, top + r * row_h + 6 * scale)
                    if hand:
                        _hand(img, pos, latin1(txt), int(hand_size * 0.85), rng, ink, 0.18)
                    else:
                        d.text(pos, latin1(txt), font=font(19 * scale), fill=black)
                replay.append("  ".join(cells))
            h = int(26 * scale) + n * row_h + int(30 * scale)
        elif f["type"] == "signature":
            line_y = y + 90 * scale
            d.line((x0, line_y, x0 + w * 0.6, line_y), fill=black, width=2)
            if val:
                pts, x = [], x0 + 20 * scale
                for _ in range(26):
                    pts.append((x, line_y - 20 * scale + rng.uniform(-16, 16) * scale))
                    x += rng.uniform(8, 18) * scale
                d.line(pts, fill=ink, width=max(1, int(3 * scale)), joint="curve")
            replay.append("%s: %s" % (f["label"], "" if not val else rng.choice(("~", "/~-", "_/\\_", ""))))
            h = int(120 * scale)
        else:
            text = _fmt_val(val)
            fw = font(hand_size if hand else 22 * scale)
            lines = _wrap(text, fw, w * (0.85 if hand else 0.95)) if wide else [text]
            box_h = int((44 + 36 * (len(lines) - 1)) * scale)
            d.line((x0, y + 26 * scale + box_h, x0 + w, y + 26 * scale + box_h), fill=grey, width=1)
            for i, ln in enumerate(lines):
                pos = (x0 + 6 * scale, y + 30 * scale + i * 36 * scale)
                if hand:
                    _hand(img, pos, latin1(ln), hand_size, rng, ink)
                else:
                    d.text(pos, latin1(ln), font=font(22 * scale), fill=black)
            replay.append("%s: %s" % (f["label"], " ".join(lines)))
            h = int(26 * scale) + box_h + int(30 * scale)
        if wide:
            col, y = 0, y + h
        elif col == 0:
            col, last_h = 1, h
        else:
            col, y = 0, y + max(h, last_h)
        if y > H - m - 200 * scale:
            break
    if col == 1:
        y += int(100 * scale)
    d.text((m, H - m), latin1("%s  Rev. %s" % (code, template.get("revision", "03/2024"))), font=font(14 * scale),
           fill=grey)
    if stamp:
        text = stamp if isinstance(stamp, str) else "RECEIVED"
        sf = font(40 * scale)
        tw = int(sf.getlength(text) + 50 * scale)
        layer = Image.new("L", (tw, int(90 * scale)), 0)
        ld = ImageDraw.Draw(layer)
        ld.rectangle((3, 3, tw - 4, int(86 * scale)), outline=200, width=max(2, int(5 * scale)))
        ld.text((25 * scale, 18 * scale), text, font=sf, fill=200)
        layer = layer.rotate(rng.uniform(-18, 18), expand=True, resample=Image.Resampling.BICUBIC)
        img.paste(Image.new("RGB", layer.size, (200, 40, 50)), (int(W * 0.55), int(H * rng.uniform(0.12, 0.4))),
                  layer)
        replay.append(text if rng.random() < 0.5 else ocr_corrupt(rng, text, 0.8))
    if q.get("crease"):
        cy = int(H * rng.uniform(0.45, 0.55))
        for i in range(int(6 * scale) + 1):
            d.line((0, cy + i, W, cy + i + int(rng.uniform(-6, 6))), fill=(200, 200, 200) if mode == "RGB" else 200)
    level = 0.8 if q.get("low-contrast") or q.get("low_contrast") else 0.35
    if q.get("noise"):
        level = min(1.0, level + 0.3)
    if q.get("fax"):
        hdr = "%s 08:%02d  FROM: %s  TO: SERVICE DESK  P.01/01" % (
            est.as_of.strftime("%b %d %Y").upper(), number % 60, latin1(est.company.upper()))
        d.text((int(20 * scale), int(6 * scale)), hdr, font=font(int(15 * scale)),
               fill=(40, 40, 40) if mode == "RGB" else 40)
        replay.insert(0, hdr)
        level = min(1.0, level + 0.15)
    angle = float(q.get("rotation") or 0) + float(q.get("skew") or 0)
    if img.mode == "RGB":
        # Same speckle in every channel (paper dirt is grey, not coloured).
        seed = rng.random()
        img = Image.merge("RGB", [degrade(ch, random.Random(seed), level, 0, scale, punch=False)
                                  for ch in img.split()])
        if angle:
            img = img.rotate(angle, resample=Image.Resampling.BICUBIC, expand=abs(angle) >= 45,
                             fillcolor=(235, 235, 235))
    else:
        img = degrade(img, rng, level, angle, scale, punch=False)
    if q.get("fax"):
        # A fax is a 1-bit image: hard black and white, no greys, no colour.
        img = img.convert("L").point(lambda v: 0 if v < 195 else 255)
    img = _scan_palette(img)
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    rate = (0.04 if q.get("fax") else 0) + (0.06 if hand else 0.02) + (0.05 if level > 0.5 else 0) + abs(float(q.get("skew") or 0)) * 0.01
    if abs(float(q.get("rotation") or 0)) >= 45:
        text = "\n".join(ocr_garbage(rng, ln) for ln in replay if ln.strip())
    else:
        text = "\n".join(ocr_corrupt(rng, ln, rate) for ln in replay)
    return buf.getvalue(), text + "\n"


def _scan_palette(img: Image.Image) -> Image.Image:
    """Store like a document scanner does: 8 grey levels plus 8 red (stamps) and 8 blue (pen ink) shades.

    A 24-colour palette PNG is about 1/8 the size of full RGB and still looks scanned.
    """
    L = img.convert("L")
    idx = L.point(lambda v: v >> 5)
    if img.mode == "RGB":
        r, g, b = img.split()
        red = ImageChops.subtract(r, g).point(lambda v: 8 if v > 40 else 0)
        blue = ImageChops.subtract(b, r).point(lambda v: 16 if v > 30 else 0)
        idx = ImageChops.add(ImageChops.add(idx, red), blue)
    pal = []
    for k in range(32):
        v = (k % 8) * 32 + 16
        if k < 8:
            pal += [v, v, v]
        elif k < 16:
            pal += [min(255, v + 90), int(v * 0.55), int(v * 0.6)]
        else:
            pal += [int(v * 0.5), int(v * 0.6), min(255, v + 100)]
    out = Image.frombytes("P", L.size, idx.tobytes())
    out.putpalette(pal)
    return out


def _truthy(v) -> bool:
    return str(v).strip().lower() in ("1", "true", "yes", "y", "x", "on", "checked")


def _fmt_val(v) -> str:
    if v is None:
        return ""
    if isinstance(v, (list, tuple)):
        return ", ".join(_fmt_val(x) for x in v)
    if isinstance(v, (dt.date, dt.datetime)):
        return v.isoformat()
    return str(v)
