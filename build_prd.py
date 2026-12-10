"""Renders prd_content.DOC to Take-Me-Back-PRD.docx (for Google Docs) and prd.html (printed to PDF)."""
import os, html
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import docx.opc.constants as C
from prd_content import DOC

D = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(D, "shots", "doc")
INK, MUTED, BLUE = RGBColor(0x20, 0x21, 0x24), RGBColor(0x5F, 0x63, 0x68), RGBColor(0x1A, 0x73, 0xE8)
HEAD_FILL, ZEBRA, LINE = "1A73E8", "F8F9FA", "DADCE0"

# ============================================================ DOCX
doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Inches(0.85); s.top_margin = s.bottom_margin = Inches(0.8)
st = doc.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(10.5); st.font.color.rgb = INK
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
st.paragraph_format.space_after = Pt(7); st.paragraph_format.line_spacing = 1.2

def link(par, text, url, size=None, color="1A73E8"):
    r_id = par.part.relate_to(url, C.RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), r_id)
    r = OxmlElement("w:r"); rPr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), color); rPr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "none"); rPr.append(u)
    if size:
        sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(size * 2))); rPr.append(sz)
    r.append(rPr); t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); r.append(t); h.append(r)
    par._p.append(h)

def rich(par, parts, size=None):
    if isinstance(parts, str): parts = [parts]
    for p in parts:
        if isinstance(p, str): r = par.add_run(p)
        elif p[0] == "b": r = par.add_run(p[1]); r.bold = True
        elif p[0] == "i": r = par.add_run(p[1]); r.italic = True; r.font.color.rgb = MUTED
        elif p[0] == "l": link(par, p[1], p[2], size); continue
        if size: r.font.size = Pt(size)

def cell_fill(cell, hex_):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hex_); tcPr.append(sh)

def table_frame(t, borders=True, pad=90):
    tblPr = t._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for side in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        e = OxmlElement(f"w:{side}")
        if borders and side not in ("left", "right", "insideV"):
            e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), LINE)
        else:
            e.set(qn("w:val"), "nil")
        b.append(e)
    tblPr.append(b)
    m = OxmlElement("w:tblCellMar")
    for side in ["top", "bottom", "left", "right"]:
        e = OxmlElement(f"w:{side}"); e.set(qn("w:w"), str(pad if side in ("top", "bottom") else 120)); e.set(qn("w:type"), "dxa"); m.append(e)
    tblPr.append(m)
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)

def set_widths(t, widths):
    grid = t._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths[i] * 1440)))
    tw = OxmlElement("w:tblW"); tw.set(qn("w:w"), str(int(sum(widths) * 1440))); tw.set(qn("w:type"), "dxa")
    old = t._tbl.tblPr.find(qn("w:tblW"))
    if old is not None: t._tbl.tblPr.remove(old)
    t._tbl.tblPr.append(tw)
    for row in t.rows:
        trPr = row._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); trPr.append(cs)
        for i, w in enumerate(widths): row.cells[i].width = Inches(w)

def spacer(pt=4):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(pt); p.paragraph_format.line_spacing = 0.6

def d_table(headers, rows, widths):
    t = doc.add_table(rows=1, cols=len(headers)); t.alignment = WD_TABLE_ALIGNMENT.CENTER; table_frame(t)
    hp = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); hp.append(th)
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; cell_fill(c, HEAD_FILL); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h); r.bold = True; r.font.size = Pt(9.5); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for k, row in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(row):
            if k % 2: cell_fill(cells[i], ZEBRA)
            p = cells[i].paragraphs[0]; p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.15
            rich(p, v, size=9.5)
            if i == 0 and headers[0] in ("", "#"):
                for r in p.runs: r.bold = True
    set_widths(t, widths); spacer(6)

def d_figure(fname, caption, width):
    doc.add_picture(os.path.join(IMG, fname), width=Inches(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.paragraphs[-1].paragraph_format.space_after = Pt(2)
    c = doc.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = c.add_run(caption); r.font.size = Pt(9); r.font.color.rgb = MUTED; c.paragraph_format.space_after = Pt(12)

def d_heading(level, text):
    h = doc.add_heading(level=level); r = h.add_run(text); r.font.name = "Arial"; r.bold = True
    r.font.size = Pt(16 if level == 1 else 12.5); r.font.color.rgb = BLUE if level == 1 else INK
    h.paragraph_format.space_before = Pt(22 if level == 1 else 12); h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True

for blk in DOC:
    k = blk[0]
    if k == "title":
        p = doc.add_paragraph(); r = p.add_run(blk[1]); r.font.size = Pt(30); r.bold = True; p.paragraph_format.space_after = Pt(0)
    elif k == "subtitle":
        p = doc.add_paragraph(); r = p.add_run(blk[1]); r.font.size = Pt(14); r.font.color.rgb = MUTED; p.paragraph_format.space_after = Pt(16)
    elif k == "lead":
        p = doc.add_paragraph(); rich(p, blk[1], size=12); p.paragraph_format.line_spacing = 1.3; p.paragraph_format.space_after = Pt(14)
    elif k == "kv":
        t = doc.add_table(rows=0, cols=2); table_frame(t, pad=60)
        for key, val in blk[1]:
            c = t.add_row().cells; cell_fill(c[0], "F1F3F4")
            p0 = c[0].paragraphs[0]; r = p0.add_run(key); r.bold = True; r.font.size = Pt(9.5); p0.paragraph_format.space_after = Pt(0)
            p1 = c[1].paragraphs[0]; rich(p1, val, size=9.5); p1.paragraph_format.space_after = Pt(0)
        set_widths(t, [1.5, 5.1]); spacer(10)
    elif k == "h1": d_heading(1, blk[1])
    elif k == "h2": d_heading(2, blk[1])
    elif k == "p": rich(doc.add_paragraph(), blk[1])
    elif k in ("bullets", "numbered"):
        for n, it in enumerate(blk[1], 1):
            q = doc.add_paragraph(); pf = q.paragraph_format
            pf.left_indent = Inches(0.32); pf.first_line_indent = Inches(-0.27); pf.space_after = Pt(3)
            pf.tab_stops.add_tab_stop(Inches(0.32))
            q.add_run(f"{n}.\t"); rich(q, it)
        spacer(4)
    elif k == "table": d_table(*blk[1:])
    elif k == "figure": d_figure(*blk[1:])
    elif k == "pair":
        t = doc.add_table(rows=1, cols=2); table_frame(t, borders=False, pad=40); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for cell, (f, cap) in zip(t.rows[0].cells, blk[1:]):
            p = cell.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(os.path.join(IMG, f), width=Inches(3.15))
            c = cell.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = c.add_run(cap); r.font.size = Pt(9); r.font.color.rgb = MUTED
        set_widths(t, [3.3, 3.3]); spacer(8)
    elif k == "twocol":
        (lt, li), (rt, ri) = blk[1], blk[2]
        t = doc.add_table(rows=1, cols=2); table_frame(t, pad=100)
        for cell, title_, items, fill in [(t.rows[0].cells[0], lt, li, "E6F4EA"), (t.rows[0].cells[1], rt, ri, "FCE8E6")]:
            cell_fill(cell, fill); p = cell.paragraphs[0]; r = p.add_run(title_); r.bold = True
            for x in items:
                q = cell.add_paragraph(style="List Bullet"); q.paragraph_format.space_after = Pt(2); r = q.add_run(x); r.font.size = Pt(10)
        set_widths(t, [3.3, 3.3]); spacer(8)

doc.save(os.path.join(D, "Take-Me-Back-PRD.docx"))

# ============================================================ HTML (for the PDF)
def h_parts(parts):
    if isinstance(parts, str): parts = [parts]
    out = []
    for p in parts:
        if isinstance(p, str): out.append(html.escape(p))
        elif p[0] == "b": out.append(f"<b>{html.escape(p[1])}</b>")
        elif p[0] == "i": out.append(f"<i>{html.escape(p[1])}</i>")
        elif p[0] == "l": out.append(f'<a href="{p[2]}">{html.escape(p[1])}</a>')
    return "".join(out)

H = []
for blk in DOC:
    k = blk[0]
    if k == "title": H.append(f"<h1 class=title>{blk[1]}</h1>")
    elif k == "subtitle": H.append(f"<p class=sub>{blk[1]}</p>")
    elif k == "lead": H.append(f"<p class=lead>{h_parts(blk[1])}</p>")
    elif k == "kv": H.append("<table class=kv>" + "".join(f"<tr><th>{a}</th><td>{h_parts(b)}</td></tr>" for a, b in blk[1]) + "</table>")
    elif k == "h1": H.append(f"<h2>{html.escape(blk[1])}</h2>")
    elif k == "h2": H.append(f"<h3>{html.escape(blk[1])}</h3>")
    elif k == "p": H.append(f"<p>{h_parts(blk[1])}</p>")
    elif k == "bullets": H.append("<ol>" + "".join(f"<li>{h_parts(x)}</li>" for x in blk[1]) + "</ol>")
    elif k == "numbered": H.append("<ol>" + "".join(f"<li>{h_parts(x)}</li>" for x in blk[1]) + "</ol>")
    elif k == "table":
        hd, rows, w = blk[1:]; tot = sum(w)
        cols = "".join(f'<col style="width:{x/tot*100:.1f}%">' for x in w)
        first_bold = hd[0] in ("", "#")
        body = "".join("<tr>" + "".join(f"<td{' class=k' if (i == 0 and first_bold) else ''}>{h_parts(v)}</td>" for i, v in enumerate(r)) + "</tr>" for r in rows)
        H.append(f"<table class=data><colgroup>{cols}</colgroup><thead><tr>" + "".join(f"<th>{html.escape(x)}</th>" for x in hd) + f"</tr></thead><tbody>{body}</tbody></table>")
    elif k == "figure":
        H.append(f'<figure><img src="shots/doc/{blk[1]}" style="width:{blk[3]/6.8*100:.0f}%"><figcaption>{html.escape(blk[2])}</figcaption></figure>')
    elif k == "pair":
        H.append('<div class=pair>' + "".join(f'<figure><img src="shots/doc/{f}"><figcaption>{html.escape(c)}</figcaption></figure>' for f, c in blk[1:]) + "</div>")
    elif k == "twocol":
        (lt, li), (rt, ri) = blk[1], blk[2]
        H.append(f'<div class=two><div class=yes><b>{lt}</b><ul>' + "".join(f"<li>{x}</li>" for x in li) + f'</ul></div><div class=no><b>{rt}</b><ul>' + "".join(f"<li>{x}</li>" for x in ri) + "</ul></div></div>")

CSS = """
@page{size:A4;margin:18mm 17mm}
body{font-family:Arial,Helvetica,sans-serif;color:#202124;font-size:10.5pt;line-height:1.55;max-width:800px;margin:0 auto}
h1.title{font-size:30pt;margin:0;letter-spacing:-.5px}
p.sub{font-size:14pt;color:#5f6368;margin:2px 0 18px}
p.lead{font-size:12pt;line-height:1.6;margin:0 0 16px}
h2{color:#1a73e8;font-size:16pt;margin:30px 0 8px;page-break-after:avoid}
h3{font-size:12.5pt;margin:18px 0 6px;page-break-after:avoid}
a{color:#1a73e8;text-decoration:none}
table{border-collapse:collapse;width:100%;margin:8px 0 16px;font-size:9.5pt;line-height:1.4}
table.data{table-layout:fixed}
table.data th{background:#1a73e8;color:#fff;text-align:left;font-weight:bold;padding:7px 9px}
table.data td{padding:7px 9px;border-bottom:1px solid #dadce0;vertical-align:top}
table.data tbody tr:nth-child(even) td{background:#f8f9fa}
table.data td.k{font-weight:bold}
tr{page-break-inside:avoid}
table.kv th{background:#f1f3f4;text-align:left;width:140px;padding:6px 10px;border-bottom:1px solid #fff}
table.kv td{padding:6px 10px;border-bottom:1px solid #f1f3f4}
figure{margin:14px 0;text-align:center;page-break-inside:avoid}
figure img{max-width:100%;border:1px solid #e8eaed;border-radius:8px}
figcaption{font-size:9pt;color:#5f6368;margin-top:4px}
.pair{display:flex;gap:16px;page-break-inside:avoid}.pair figure{flex:1;margin:6px 0}.pair img{width:100%}
.two{display:flex;gap:12px;margin:8px 0 14px}.two>div{flex:1;padding:12px 14px;border-radius:8px}
.yes{background:#e6f4ea}.no{background:#fce8e6}.two ul{margin:6px 0 0;padding-left:18px}
ul,ol{margin:4px 0 12px;padding-left:22px} li{margin:3px 0}
"""
open(os.path.join(D, "prd.html"), "w").write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Take Me Back - PRD</title><style>{CSS}</style></head><body>{"".join(H)}</body></html>')
print("built")
