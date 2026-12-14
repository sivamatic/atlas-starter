"""Renderers for authored documents: clean Markdown, Confluence-like wiki HTML, text PDF and DOCX."""
from __future__ import annotations

import datetime as dt
import html
import io
import re
from xml.sax.saxutils import escape as xesc

import yaml
from fpdf import FPDF
from fpdf.fonts import FontFace
from fpdf.enums import XPos, YPos

from . import md
from .core import stable_int
from .det import latin1, mojibake, write_zip

KIND_SECTION = {
    "kb": "Knowledge base", "policy": "Policies", "sop": "Standard operating procedures", "runbook": "Runbooks",
    "contract": "Contracts", "form-guide": "Form guides", "faq": "FAQ", "memo": "Memos", "release-note": "Release notes",
    "postmortem": "Postmortems", "spec": "Specifications", "training": "Training",
}


def page_id(doc_id: str) -> int:
    return 100000000 + stable_int("page", doc_id) % 900000000


def wiki_name(doc) -> str:
    title = re.sub(r"[^A-Za-z0-9]+", "-", doc.title).strip("-")[:80] or "page"
    return "%s_%d.html" % (title, page_id(doc.id))


def space_name(est) -> str:
    return str(est.meta.get("wiki_space") or "%s %s" % (est.company.split()[0], est.meta.get("domain", "Wiki")))


def space_key(est) -> str:
    words = re.findall(r"[A-Za-z]+", space_name(est))
    return ("".join(w[0] for w in words).upper() or "WIKI")[:6]


def _fmt_date(d) -> str:
    return d.strftime("%b %d, %Y")


def doc_text(doc, est) -> str:
    """The document body as plain text (title first). Applies the mojibake defect if the doc has one."""
    text = md.blocks_to_text(md.parse(doc.body), doc.title)
    if "encoding-mojibake" in est.defect_kinds(doc.defects):
        text = mojibake(text)
    return text


# ---------------------------------------------------------------- Markdown (clean export, e.g. a docs repo)

def render_md(doc, est) -> bytes:
    fm = ["---"]
    for k in ("id", "title", "kind", "owner", "version", "effective", "status", "supersedes", "acl"):
        v = doc.fm.get(k, "")
        if isinstance(v, (list, tuple)):
            v = ", ".join(str(x) for x in v)
        # safe_dump quotes values YAML would misread ("INC-4100: review", "yes", "2.1"); dates stay dates.
        fm.append(yaml.safe_dump({k: "" if v is None else v}, allow_unicode=True, sort_keys=False,
                                 default_flow_style=False, width=10000).rstrip("\n"))
    fm.append("---")
    body = doc.body.strip() + "\n"
    if "encoding-mojibake" in est.defect_kinds(doc.defects):
        body = mojibake(body)
    if "missing-metadata" in est.defect_kinds(doc.defects):
        return ("# %s\n\n%s" % (doc.title, body)).encode("utf-8")
    return ("\n".join(fm) + "\n\n# " + doc.title + "\n\n" + body).encode("utf-8")


# ---------------------------------------------------------------- Confluence-like wiki export

WIKI_CSS = """/* site.css - trimmed export stylesheet */
body{font-family:-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#172b4d;margin:0}
#page{max-width:1100px;margin:0 auto}#main{padding:20px}#breadcrumbs{list-style:none;padding:0;font-size:12px}
#breadcrumbs li{display:inline}#breadcrumbs li+li:before{content:" / "}.pagetitle{font-size:24px}
.page-metadata{color:#6b778c;font-size:12px}.confluenceTable{border-collapse:collapse}
.confluenceTh,.confluenceTd{border:1px solid #c1c7d0;padding:7px 10px;vertical-align:top}
.confluenceTh{background:#f4f5f7}.confluence-information-macro{border-radius:3px;padding:10px 10px 10px 36px;margin:10px 0}
.confluence-information-macro-note{background:#fffae6}.confluence-information-macro-information{background:#deebff}
.code.panel{border:1px solid #c1c7d0;background:#f4f5f7}#footer{font-size:11px;color:#6b778c;padding:20px}
.pageSection{margin-top:30px}.aui-label{background:#dfe1e6;border-radius:3px;padding:1px 5px;margin-right:3px}
"""


def _wiki_body(doc, est, blocks, names) -> str:
    def link_map(url):
        if re.fullmatch(r"[A-Za-z0-9._-]+", url):
            target = est.doc(url)
            if target is not None:
                return names[target.id]
            return "/wiki/pages/createpage.action?spaceKey=%s&title=%s" % (space_key(est), url)
        return url

    out = []
    toc_done = False
    for b in blocks:
        k = b[0]
        if k == "h":
            if not toc_done and len([x for x in blocks if x[0] == "h"]) >= 4:
                toc_done = True
                items = "".join('<li><span class="toc-item-body"><a class="toc-link" href="#%s">%s</a></span></li>'
                                % (_anchor(doc, x[2]), html.escape(md.plain(x[2])))
                                for x in blocks if x[0] == "h" and x[1] <= 2)
                out.append('<div class="toc-macro rbtoc%d"><ul class="toc-indentation">%s</ul></div>'
                           % (page_id(doc.id) % 10000000, items))
            lvl = min(6, b[1] if b[1] > 1 else 1)
            out.append('<h%d id="%s">%s</h%d>' % (lvl, _anchor(doc, b[2]), md.to_html(b[2], link_map), lvl))
        elif k == "p":
            out.append("<p>%s</p>" % md.to_html(b[1], link_map))
        elif k in ("ul", "ol"):
            tag = "ul" if k == "ul" else "ol"
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % md.to_html(i, link_map) for i in b[1]), tag))
        elif k == "table":
            head = "".join('<th class="confluenceTh">%s</th>' % md.to_html(c, link_map) for c in b[1])
            rows = "".join("<tr>%s</tr>" % "".join('<td class="confluenceTd">%s</td>' % md.to_html(c, link_map)
                                                    for c in r) for r in b[2])
            out.append('<div class="table-wrap"><table class="confluenceTable"><tbody><tr>%s</tr>%s</tbody>'
                       '</table></div>' % (head, rows))
        elif k == "code":
            out.append('<div class="code panel pdl" style="border-width: 1px;"><div class="codeContent panelContent'
                       ' pdl"><pre class="syntaxhighlighter-pre" data-syntaxhighlighter-params="brush: bash; gutter:'
                       ' false; theme: Confluence" data-theme="Confluence">%s</pre></div></div>' % html.escape(b[1]))
        elif k == "quote":
            kind = "note" if re.search(r"(?i)\b(warning|important|note|do not|never)\b", b[1]) else "information"
            out.append('<div class="confluence-information-macro confluence-information-macro-%s"><span class="aui-icon'
                       ' aui-icon-small aui-iconfont-%s confluence-information-macro-icon"></span><div class="'
                       'confluence-information-macro-body"><p>%s</p></div></div>'
                       % (kind, "warning" if kind == "note" else "info", md.to_html(b[1], link_map)))
        elif k == "hr":
            out.append("<hr/>")
    return "\n".join(out)


def _anchor(doc, heading: str) -> str:
    return "%s-%s" % (re.sub(r"[^A-Za-z0-9]", "", doc.title)[:40],
                      re.sub(r"[^A-Za-z0-9]", "", md.plain(heading))[:40])


def render_wiki(doc, est, names, attachments=(), others=()) -> bytes:
    """Confluence 'HTML export' page with the usual breadcrumb, metadata, labels, attachments and footer."""
    blocks = md.parse(doc.body)
    kinds = est.defect_kinds(doc.defects)
    heavy = "boilerplate-heavy" in kinds
    space = space_name(est)
    section = KIND_SECTION.get(str(doc.fm.get("kind")), "Pages")
    rng_n = stable_int("wiki", doc.id)
    modified = doc.effective + dt.timedelta(days=rng_n % 21)
    editor = _person_name(est, rng_n >> 8, doc.fm.get("owner"))
    body = _wiki_body(doc, est, blocks, names)
    labels = [str(doc.fm.get("kind", "page")), str(doc.fm.get("status", ""))]
    labels = [lbl for lbl in labels if lbl and lbl != "current"]
    parts = [
        '<!DOCTYPE html>', '<html>', '<head>',
        '<title>%s : %s</title>' % (html.escape(space), html.escape(doc.title)),
        '<link rel="stylesheet" href="styles/site.css" type="text/css" />',
        '<META http-equiv="Content-Type" content="text/html; charset=UTF-8">', '</head>',
        '<body class="theme-default aui-theme-default">', '<div id="page">',
        '<div id="main" class="aui-page-panel">', '<div id="main-header">', '<div id="breadcrumb-section">',
        '<ol id="breadcrumbs">',
        '<li class="first"><span><a href="index.html">%s</a></span></li>' % html.escape(space),
        '<li><span><a href="index.html#%s">%s</a></span></li>' % (re.sub(r"\W", "", section), html.escape(section)),
        '</ol>', '</div>',
        '<h1 id="title-heading" class="pagetitle">', '<span id="title-text"> %s : %s </span>'
        % (html.escape(space), html.escape(doc.title)), '</h1>', '</div>',
        '<div id="content" class="view">',
        '<div class="page-metadata">', 'Created by <span class=\'author\'> %s</span>, last modified by <span '
        'class=\'editor\'> %s</span> on %s' % (html.escape(str(doc.fm.get("owner", "Unknown User"))),
                                               html.escape(editor), _fmt_date(modified)), '</div>',
    ]
    if heavy:
        parts += ['<div class="page-restrictions"><span class="aui-icon aui-icon-small aui-iconfont-locked"></span>'
                  ' Restrictions apply</div>',
                  '<div class="page-banner">This page was migrated from the old intranet. Some links and images may'
                  ' not work. Report problems to the wiki admins.</div>']
    parts += ['<div id="main-content" class="wiki-content group">', body, '</div>']
    if labels:
        parts += ['<div class="labels-section"><span>Labels:</span> %s</div>'
                  % " ".join('<a class="aui-label" href="#">%s</a>' % html.escape(lbl) for lbl in labels)]
    if attachments:
        parts += ['<div class="pageSection group">', '<div class="pageSectionHeader">',
                  '<h2 id="attachments" class="pageSectionTitle">Attachments:</h2>', '</div>',
                  '<div class="greybox" align="left">']
        parts += ['<img src="images/icons/bullet_blue.gif" height="8" width="8" alt=""/> <a href="attachments/%d/%s">'
                  '%s</a> (application/octet-stream)<br/>' % (page_id(doc.id), html.escape(a), html.escape(a))
                  for a in attachments]
        parts += ['</div>', '</div>']
    if heavy:
        parts += ['<div class="pageSection group"><h2 class="pageSectionTitle">Comments:</h2>',
                  '<table class="comments"><tr><td>%s: Is this still current? The link in step 3 goes nowhere.'
                  '</td></tr><tr><td>%s: +1, same question. Can we archive the old version?</td></tr></table></div>'
                  % (html.escape(_person_name(est, rng_n >> 16)), html.escape(_person_name(est, rng_n >> 24)))]
        recent = [o for o in others if o.id != doc.id][:8]
        parts += ['<div class="recently-updated"><h3>Recently updated</h3><ul>%s</ul></div>'
                  % "".join('<li><a href="%s">%s</a></li>' % (names[o.id], html.escape(o.title)) for o in recent)]
    parts += ['</div>', '</div>',
              '<div id="footer" role="contentinfo">', '<section class="footer-body">',
              '<p>Document generated by Confluence on %s %02d:%02d</p>' % (_fmt_date(est.as_of), 9 + rng_n % 8,
                                                                           rng_n % 60),
              '<div id="footer-logo"><a href="http://www.atlassian.com/">Atlassian</a></div>',
              '</section>', '</div>', '</div>', '</body>', '</html>', '']
    text = "\n".join(parts)
    if "encoding-mojibake" in kinds:
        text = text.replace(body, mojibake(body))
    return text.encode("utf-8")


def render_wiki_index(est, docs, names) -> bytes:
    groups = {}
    for d in docs:
        groups.setdefault(KIND_SECTION.get(str(d.fm.get("kind")), "Pages"), []).append(d)
    parts = ['<!DOCTYPE html>', '<html><head><title>%s</title>' % html.escape(space_name(est)),
             '<link rel="stylesheet" href="styles/site.css" type="text/css" />',
             '<META http-equiv="Content-Type" content="text/html; charset=UTF-8"></head>',
             '<body class="theme-default aui-theme-default"><div id="page"><div id="main" class="aui-page-panel">',
             '<h1 id="title-heading" class="pagetitle"><span id="title-text"> %s </span></h1>'
             % html.escape(space_name(est)),
             '<div class="pageSection"><h2>Available Pages:</h2><ul>']
    for section in sorted(groups):
        parts.append('<li id="%s">%s<ul>' % (re.sub(r"\W", "", section), html.escape(section)))
        for d in sorted(groups[section], key=lambda x: x.title.lower()):
            parts.append('<li><a href="%s">%s</a></li>' % (names[d.id], html.escape(d.title)))
        parts.append('</ul></li>')
    parts += ['</ul></div></div><div id="footer" role="contentinfo"><section class="footer-body"><p>Document '
              'generated by Confluence on %s 09:00</p></section></div></div></body></html>' % _fmt_date(est.as_of), '']
    return "\n".join(parts).encode("utf-8")


def _person_name(est, n: int, default=None) -> str:
    people = [str(p.get("name")) for p in est.personas if p.get("name")]
    if default and n % 3 == 0:
        return str(default)
    return people[n % len(people)] if people else (str(default) if default else "Wiki Admin")


# ---------------------------------------------------------------- PDF (text)

class _DocPDF(FPDF):
    def __init__(self, est, doc, heavy: bool):
        super().__init__(format="letter", unit="mm")
        self.est, self.doc, self.heavy = est, doc, heavy
        self.set_auto_page_break(True, margin=22)
        self.set_margins(18, 24, 18)

    def header(self):
        self.set_font("helvetica", "B", 8)
        self.set_text_color(60, 60, 60)
        self.set_xy(18, 9)
        self.cell(90, 4, latin1(self.est.company.upper()))
        self.set_font("helvetica", "", 8)
        self.cell(0, 4, latin1("%s  |  v%s" % (self.doc.id, self.doc.fm.get("version", "1.0"))), align="R")
        if self.heavy:
            self.set_xy(18, 13)
            self.cell(90, 4, latin1(self.doc.title[:70]))
            self.cell(0, 4, "CONFIDENTIAL - INTERNAL USE ONLY", align="R")
        self.set_draw_color(150, 150, 150)
        y = 18 if self.heavy else 14
        self.line(18, y, self.w - 18, y)
        self.set_text_color(0, 0, 0)
        self.set_y(24)

    def footer(self):
        self.set_y(-16)
        self.set_font("helvetica", "", 7)
        self.set_text_color(90, 90, 90)
        left = "Uncontrolled when printed. Printed %s." % self.est.as_of.isoformat() if self.heavy else \
            "Effective %s" % self.doc.effective.isoformat()
        self.cell(100, 4, latin1(left))
        self.cell(0, 4, "Page %d of {nb}" % self.page_no(), align="R")
        if self.heavy:
            self.set_xy(18, self.h - 12)
            self.cell(0, 4, latin1("(c) %d %s. Owner: %s. Classification: %s." % (
                self.est.as_of.year, self.est.company, self.doc.fm.get("owner", ""),
                ", ".join(self.doc.acl))), align="L")
        self.set_text_color(0, 0, 0)


def render_pdf(doc, est) -> bytes:
    kinds = est.defect_kinds(doc.defects)
    two_col = "multi-column-pdf" in kinds
    heavy = "header-footer-repeat" in kinds or str(doc.fm.get("kind")) in ("policy", "contract", "sop")
    broken = "broken-table-in-pdf" in kinds
    pdf = _DocPDF(est, doc, heavy)
    when = dt.datetime.combine(doc.effective, dt.time(9, 0), tzinfo=dt.timezone.utc)
    pdf.set_creation_date(when)
    pdf.set_title(latin1(doc.title))
    pdf.set_author(latin1(str(doc.fm.get("owner", ""))))
    pdf.set_subject(latin1(str(doc.fm.get("kind", ""))))
    pdf.set_creator("Microsoft Word for Microsoft 365" if stable_int("creator", doc.id) % 2 else "Writer")
    pdf.set_producer("Acrobat PDFMaker 23 for Word" if stable_int("creator", doc.id) % 2 else "LibreOffice 7.6")
    pdf.alias_nb_pages()
    pdf.add_page()
    # title block
    pdf.set_font("helvetica", "B", 17)
    pdf.multi_cell(0, 8, latin1(doc.title), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1)
    pdf.set_font("helvetica", "", 8.5)
    meta = [("Document ID", doc.id), ("Version", str(doc.fm.get("version", ""))),
            ("Effective", doc.effective.isoformat()), ("Owner", str(doc.fm.get("owner", ""))),
            ("Status", str(doc.fm.get("status", "")).capitalize())]
    if doc.fm.get("supersedes"):
        meta.append(("Supersedes", str(doc.fm.get("supersedes"))))
    for k, v in meta:
        pdf.set_font("helvetica", "B", 8.5)
        pdf.cell(28, 4.6, latin1(k))
        pdf.set_font("helvetica", "", 8.5)
        pdf.cell(0, 4.6, latin1(v), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)
    blocks = md.parse(doc.body)
    moj = "encoding-mojibake" in kinds

    def t(s):
        s = md.plain(s)
        return latin1(mojibake(s) if moj else s)

    if two_col:
        _pdf_columns(pdf, blocks, t, broken)
    else:
        for b in blocks:
            _pdf_block(pdf, b, t, broken, pdf.epw)
    return bytes(pdf.output())


def _pdf_block(pdf, b, t, broken, width):
    k = b[0]
    if k == "h":
        pdf.ln(2)
        size = {1: 14, 2: 12.5, 3: 11}.get(b[1], 10.5)
        pdf.set_font("helvetica", "B", size)
        pdf.multi_cell(width, size * 0.5, t(b[2]), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1)
    elif k == "p":
        pdf.set_font("helvetica", "", 10)
        pdf.multi_cell(width, 5, t(b[1]), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(2)
    elif k in ("ul", "ol"):
        pdf.set_font("helvetica", "", 10)
        for n, item in enumerate(b[1], 1):
            mark = "%d." % n if k == "ol" else "-"
            pdf.set_x(pdf.l_margin + 3)
            pdf.cell(6, 5, mark)
            pdf.multi_cell(width - 9, 5, t(item), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(2)
    elif k == "table":
        _pdf_table(pdf, b[1], b[2], t, broken)
    elif k == "code":
        pdf.set_font("courier", "", 8.5)
        pdf.set_fill_color(242, 242, 242)
        pdf.multi_cell(width, 4.2, latin1(b[1]), fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(2)
    elif k == "quote":
        pdf.set_font("helvetica", "I", 9.5)
        pdf.set_x(pdf.l_margin + 4)
        pdf.multi_cell(width - 8, 5, t(b[1]), border="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(2)
    elif k == "hr":
        pdf.ln(3)


def _pdf_table(pdf, head, rows, t, broken):
    pdf.set_font("helvetica", "", 8.5)
    ncol = max(1, len(head))
    if broken:
        # Cells placed as loose text: no rules, each cell wraps on its own, no repeated header after a page break.
        col_w = pdf.epw / ncol
        for r_i, row in enumerate([head] + rows):
            pdf.set_font("helvetica", "B" if r_i == 0 else "", 8.5)
            y0 = pdf.get_y()
            if y0 > pdf.h - 40:
                pdf.add_page()
                y0 = pdf.get_y()
            y_max = y0
            for c in range(ncol):
                txt = t(row[c] if c < len(row) else "")
                n_lines = len(pdf.multi_cell(col_w - 2, 4.2, txt, dry_run=True, output="LINES")) or 1
                pdf.set_xy(pdf.l_margin + c * col_w + (1.5 if (r_i + c) % 3 == 0 else 0), y0)
                pdf.multi_cell(col_w - 2, 4.2, txt, new_x=XPos.RIGHT, new_y=YPos.TOP)
                y_max = max(y_max, y0 + n_lines * 4.2)
            pdf.set_y(y_max + 0.8)
        pdf.ln(3)
        return
    with pdf.table(text_align="LEFT", line_height=4.6, repeat_headings=1, borders_layout="SINGLE_TOP_LINE"
                   if ncol > 5 else "ALL", headings_style=FontFace(emphasis="BOLD", fill_color=(230, 230, 230))) as table:
        for row in [head] + rows:
            r = table.row()
            for c in range(ncol):
                r.cell(t(row[c] if c < len(row) else ""))
    pdf.ln(3)


def _pdf_columns(pdf, blocks, t, broken):
    i = 0
    while i < len(blocks):
        if blocks[i][0] == "table":
            _pdf_table(pdf, blocks[i][1], blocks[i][2], t, broken)
            i += 1
            continue
        cols = pdf.text_columns(ncols=2, gutter=7, text_align="J")
        with cols:
            while i < len(blocks) and blocks[i][0] != "table":
                b = blocks[i]
                if b[0] == "h":
                    pdf.set_font("helvetica", "B", 11)
                    cols.write(t(b[2]) + "\n")
                elif b[0] in ("ul", "ol"):
                    pdf.set_font("helvetica", "", 9.5)
                    for n, item in enumerate(b[1], 1):
                        cols.write(("%d. " % n if b[0] == "ol" else "- ") + t(item) + "\n")
                    cols.write("\n")
                elif b[0] == "code":
                    pdf.set_font("courier", "", 8)
                    cols.write(latin1(b[1]) + "\n\n")
                elif b[0] in ("p", "quote"):
                    pdf.set_font("helvetica", "I" if b[0] == "quote" else "", 9.5)
                    cols.write(t(b[1]) + "\n\n")
                i += 1
        pdf.set_font("helvetica", "", 10)


# ---------------------------------------------------------------- DOCX (WordprocessingML, no library)

_W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" ' \
     'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
_BAD_XML = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _x(s: str) -> str:
    return xesc(_BAD_XML.sub("", s))


def _runs_xml(text: str, moj: bool) -> str:
    out = []
    for txt, bold, ital, code in md.runs(text):
        if moj:
            txt = mojibake(txt)
        props = ""
        if bold:
            props += "<w:b/>"
        if ital:
            props += "<w:i/>"
        if code:
            props += '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="19"/>'
        out.append('<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % ("<w:rPr>%s</w:rPr>" % props if props else "",
                                                                         _x(txt)))
    return "".join(out)


def _p(style: str, inner: str, extra: str = "") -> str:
    return '<w:p><w:pPr><w:pStyle w:val="%s"/>%s</w:pPr>%s</w:p>' % (style, extra, inner)


def render_docx(doc, est) -> bytes:
    kinds = est.defect_kinds(doc.defects)
    moj = "encoding-mojibake" in kinds
    body = [_p("Title", _runs_xml(doc.title, moj)),
            _p("Subtitle", _runs_xml("%s  |  Version %s  |  Effective %s  |  Owner: %s" % (
                doc.id, doc.fm.get("version", ""), doc.effective.isoformat(), doc.fm.get("owner", "")), False))]
    for b in md.parse(doc.body):
        k = b[0]
        if k == "h":
            body.append(_p("Heading%d" % min(3, max(1, b[1] - 1 if b[1] > 1 else 1)), _runs_xml(b[2], moj)))
        elif k == "p":
            body.append(_p("Normal", _runs_xml(b[1], moj)))
        elif k in ("ul", "ol"):
            num = "1" if k == "ul" else "2"
            for item in b[1]:
                body.append(_p("ListParagraph", _runs_xml(item, moj),
                               '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="%s"/></w:numPr>' % num))
        elif k == "table":
            ncol = max(1, len(b[1]))
            grid = "".join('<w:gridCol w:w="%d"/>' % (9000 // ncol) for _ in range(ncol))
            rows = []
            for r_i, row in enumerate([b[1]] + b[2]):
                cells = []
                for c in range(ncol):
                    txt = row[c] if c < len(row) else ""
                    inner = _runs_xml("**%s**" % txt if r_i == 0 and txt else txt, moj)
                    cells.append('<w:tc><w:tcPr><w:tcW w:w="%d" w:type="dxa"/></w:tcPr><w:p>%s</w:p></w:tc>'
                                 % (9000 // ncol, inner))
                trpr = '<w:trPr><w:tblHeader/></w:trPr>' if r_i == 0 else ""
                rows.append("<w:tr>%s%s</w:tr>" % (trpr, "".join(cells)))
            body.append('<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="0" w:type="auto"/></w:tblPr>'
                        '<w:tblGrid>%s</w:tblGrid>%s</w:tbl>' % (grid, "".join(rows)))
            body.append(_p("Normal", ""))
        elif k == "code":
            for line in b[1].split("\n"):
                body.append(_p("Code", '<w:r><w:t xml:space="preserve">%s</w:t></w:r>' % _x(line)))
        elif k == "quote":
            body.append(_p("Quote", _runs_xml(b[1], moj)))
        elif k == "hr":
            body.append(_p("Normal", ""))
    sect = ('<w:sectPr><w:headerReference w:type="default" r:id="rId4"/><w:footerReference w:type="default" '
            'r:id="rId5"/><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" '
            'w:left="1440" w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>')
    document = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:document %s><w:body>%s%s</w:body>'
                '</w:document>' % (_W, "".join(body), sect))
    when = "%sT09:00:00Z" % doc.effective.isoformat()
    core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<cp:coreProperties xmlns:cp="http://schemas.'
            'openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" '
            'xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="'
            'http://www.w3.org/2001/XMLSchema-instance"><dc:title>%s</dc:title><dc:creator>%s</dc:creator>'
            '<cp:lastModifiedBy>%s</cp:lastModifiedBy><cp:revision>%d</cp:revision><dcterms:created xsi:type="'
            'dcterms:W3CDTF">%s</dcterms:created><dcterms:modified xsi:type="dcterms:W3CDTF">%s</dcterms:modified>'
            '</cp:coreProperties>' % (_x(doc.title), _x(str(doc.fm.get("owner", ""))),
                                      _x(str(doc.fm.get("owner", ""))), 2 + stable_int("rev", doc.id) % 30,
                                      when, when))
    if "missing-metadata" in kinds:
        core = core.replace("<dc:title>%s</dc:title>" % _x(doc.title), "<dc:title>Document1</dc:title>")
    hdr = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:hdr %s><w:p><w:pPr><w:pStyle w:val="Header"/>'
           '</w:pPr><w:r><w:t xml:space="preserve">%s  |  %s</w:t></w:r></w:p></w:hdr>'
           % (_W, _x(est.company), _x(doc.id)))
    ftr = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:ftr %s><w:p><w:pPr><w:pStyle w:val="Footer"/>'
           '</w:pPr><w:r><w:t xml:space="preserve">Internal. Printed copies are uncontrolled. Page </w:t></w:r>'
           '<w:fldSimple w:instr=" PAGE "><w:r><w:t>1</w:t></w:r></w:fldSimple></w:p></w:ftr>' % _W)
    members = [
        ("[Content_Types].xml", _CONTENT_TYPES),
        ("_rels/.rels", _RELS),
        ("docProps/core.xml", core),
        ("docProps/app.xml", _APP),
        ("word/document.xml", document),
        ("word/styles.xml", _STYLES),
        ("word/numbering.xml", _NUMBERING),
        ("word/header1.xml", hdr),
        ("word/footer1.xml", ftr),
        ("word/_rels/document.xml.rels", _DOC_RELS),
    ]
    return write_zip(members, doc.effective)


_CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/><Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/><Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/><Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/></Types>"""
_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/></Relationships>"""
_DOC_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/><Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/><Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>"""
_APP = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Office Word</Application><DocSecurity>0</DocSecurity><AppVersion>16.0000</AppVersion></Properties>"""
_STYLES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/><w:sz w:val="22"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="160" w:line="259" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style><w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:rPr><w:sz w:val="48"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/><w:rPr><w:color w:val="5A5A5A"/><w:sz w:val="18"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:sz w:val="32"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:sz w:val="26"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:outlineLvl w:val="2"/></w:pPr><w:rPr><w:b/><w:sz w:val="24"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="ListParagraph"><w:name w:val="List Paragraph"/><w:basedOn w:val="Normal"/><w:pPr><w:ind w:left="720"/></w:pPr></w:style><w:style w:type="paragraph" w:styleId="Quote"><w:name w:val="Quote"/><w:basedOn w:val="Normal"/><w:rPr><w:i/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Code"><w:name w:val="Code"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="0"/></w:pPr><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="19"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Header"><w:name w:val="header"/><w:basedOn w:val="Normal"/></w:style><w:style w:type="paragraph" w:styleId="Footer"><w:name w:val="footer"/><w:basedOn w:val="Normal"/></w:style><w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/><w:tblPr><w:tblBorders><w:top w:val="single" w:sz="4" w:space="0" w:color="auto"/><w:left w:val="single" w:sz="4" w:space="0" w:color="auto"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="auto"/><w:right w:val="single" w:sz="4" w:space="0" w:color="auto"/><w:insideH w:val="single" w:sz="4" w:space="0" w:color="auto"/><w:insideV w:val="single" w:sz="4" w:space="0" w:color="auto"/></w:tblBorders></w:tblPr></w:style></w:styles>"""
_NUMBERING = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="&#8226;"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr></w:lvl></w:abstractNum><w:abstractNum w:abstractNumId="1"><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num><w:num w:numId="2"><w:abstractNumId w:val="1"/></w:num></w:numbering>"""
