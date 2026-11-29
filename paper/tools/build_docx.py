"""Build the editable Word manuscript (and optionally a review PDF) from the Markdown source.

Usage (from the repository root):
    node paper/tools/render_figures.js            # SVG -> PNG (figures/*.png)
    python paper/tools/build_docx.py paper/Research_Paper_Final_Candidate_v1.0.md [--pdf]

Requires pandoc, python-docx and (for --pdf) LibreOffice. The Markdown file is the canonical
source; this script only formats it. No values are altered: tables are converted by pandoc and
then restyled (borders, font size, repeated header rows, landscape sections for wide tables).
"""
import copy, os, re, subprocess, sys, tempfile
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

SRC = sys.argv[1]
OUT = os.path.splitext(SRC)[0] + '.docx'
PAPER_DIR = os.path.dirname(os.path.abspath(SRC))
BODY_FONT, TABLE_PT, WIDE_TABLE_PT, WIDE_COLS = 'Times New Roman', 9, 8.5, 10


def reference_docx(path):
    """Create a pandoc reference document with the manuscript typography and page numbers."""
    with open(path, 'wb') as fh:
        fh.write(subprocess.run(['pandoc', '--print-default-data-file', 'reference.docx'],
                                check=True, capture_output=True).stdout)
    doc = Document(path)
    st = doc.styles
    for s in st:
        if s.style_id in ('Normal', 'BodyText', 'FirstParagraph', 'Compact'):
            s.font.name = BODY_FONT; s.font.size = Pt(11)
            s.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'), BODY_FONT)
            pf = s.paragraph_format; pf.space_after = Pt(6); pf.line_spacing = 1.15
    by_id = {s.style_id: s for s in st}
    for sid, size in [('Title', 16), ('Heading1', 14), ('Heading2', 12), ('Heading3', 11)]:
        s = by_id[sid]; s.font.name = BODY_FONT; s.font.size = Pt(size); s.font.bold = True
        s.font.color.rgb = RGBColor(0, 0, 0); s.font.italic = False
        s.paragraph_format.keep_with_next = True; s.paragraph_format.space_before = Pt(12); s.paragraph_format.space_after = Pt(6)
    # Remove theme-font attributes so that the explicit font applies to every style.
    for rf in doc.styles.element.iter(qn('w:rFonts')):
        for attr in ['asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme']:
            rf.attrib.pop(qn(f'w:{attr}'), None)
        if rf.get(qn('w:ascii')) not in (None, 'Consolas', 'Courier New'):
            rf.set(qn('w:ascii'), BODY_FONT); rf.set(qn('w:hAnsi'), BODY_FONT)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    for side in ['left_margin', 'right_margin', 'top_margin', 'bottom_margin']:
        setattr(sec, side, Cm(2.5))
    p = sec.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    for kind, text in [('begin', None), (None, 'PAGE'), ('separate', None), ('end', None)]:
        if kind:
            el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), kind)
        else:
            el = OxmlElement('w:instrText'); el.set(qn('xml:space'), 'preserve'); el.text = text
        run._r.append(el)
    doc.save(path)


def prepare_markdown(src, dst):
    text = open(src, encoding='utf-8').read()
    # Embed PNG renderings of the SVG figures at text width; the SVG originals are unchanged.
    text = re.sub(r'!\[([^\]]*)\]\((figures/[^)]+)\.svg\)', r'![\1](\2.png){width=16cm}', text)
    open(dst, 'w', encoding='utf-8').write(text)


def set_cell_borders(tbl):
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        e = OxmlElement(f'w:{edge}'); e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4'); e.set(qn('w:color'), '808080')
        borders.append(e)
    for old in tblPr.findall(qn('w:tblBorders')):
        tblPr.remove(old)
    tblPr.append(borders)


def format_table(tbl, wide):
    set_cell_borders(tbl)
    tblPr = tbl._tbl.tblPr
    for tag in ['w:tblW', 'w:tblLayout']:
        for old in tblPr.findall(qn(tag)):
            tblPr.remove(old)
    # Fixed layout with content-proportional column widths: long tokens (condition keys,
    # interval strings) get enough room so that words are not broken across lines.
    total = 14004 if wide else 9071  # text width in twentieths of a point (A4, 2.5 cm margins)
    rows = [[c.text for c in r.cells] for r in tbl.rows]
    ncols = len(rows[0])
    weights = []
    for j in range(ncols):
        col = [r[j] for r in rows if j < len(r)]
        longest_token = max((len(tok) for s in col for tok in s.split()), default=1)
        longest_cell = max((len(s) for s in col[1:]), default=1)
        weights.append(max(longest_token * 1.15, min(longest_cell, 24), 4) + 3)  # +3 for cell padding
    widths = [int(total * w / sum(weights)) for w in weights]
    w = OxmlElement('w:tblW'); w.set(qn('w:w'), str(total)); w.set(qn('w:type'), 'dxa'); tblPr.append(w)
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    grid = tbl._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn('w:gridCol'))):
        gc.set(qn('w:w'), str(widths[j]))
    for r in tbl._tbl.findall(qn('w:tr')):
        for j, tc in enumerate(r.findall(qn('w:tc'))):
            tcPr = tc.get_or_add_tcPr()
            for old in tcPr.findall(qn('w:tcW')):
                tcPr.remove(old)
            tcW = OxmlElement('w:tcW'); tcW.set(qn('w:w'), str(widths[j])); tcW.set(qn('w:type'), 'dxa'); tcPr.insert(0, tcW)
    size = Pt(WIDE_TABLE_PT if wide else TABLE_PT)
    for r_i, row in enumerate(tbl.rows):
        trPr = row._tr.get_or_add_trPr()
        cant = OxmlElement('w:cantSplit'); trPr.append(cant)
        if r_i == 0:
            hdr = OxmlElement('w:tblHeader'); trPr.append(hdr)
        for cell in row.cells:
            for par in cell.paragraphs:
                par.paragraph_format.space_after = Pt(0); par.paragraph_format.line_spacing = 1.0
                for run in par.runs:
                    run.font.size = size; run.font.name = BODY_FONT
                    if r_i == 0:
                        run.font.bold = True


def section_break(orient):
    """A paragraph carrying sectPr: it ends the current section with the given orientation."""
    p = OxmlElement('w:p'); pPr = OxmlElement('w:pPr'); sectPr = OxmlElement('w:sectPr')
    pgSz = OxmlElement('w:pgSz')
    w, h = (16838, 11906) if orient == 'landscape' else (11906, 16838)
    pgSz.set(qn('w:w'), str(w)); pgSz.set(qn('w:h'), str(h))
    if orient == 'landscape':
        pgSz.set(qn('w:orient'), 'landscape')
    pgMar = OxmlElement('w:pgMar')
    for k in ['top', 'right', 'bottom', 'left']:
        pgMar.set(qn(f'w:{k}'), '1417')
    for k, v in [('header', '708'), ('footer', '708'), ('gutter', '0')]:
        pgMar.set(qn(f'w:{k}'), v)
    sectPr.append(pgSz); sectPr.append(pgMar); pPr.append(sectPr); p.append(pPr)
    return p


def postprocess(path):
    doc = Document(path)
    body = doc.element.body
    # Drop empty trailing paragraphs (they would create a blank final page).
    for e in reversed(list(body.iterchildren())):
        if e.tag == qn('w:sectPr') or e.tag == qn('w:bookmarkEnd'):
            continue
        if e.tag == qn('w:p') and not ''.join(x.text or '' for x in e.iter(qn('w:t'))).strip() and not e.findall('.//' + qn('w:drawing')):
            body.remove(e); continue
        break
    elems = list(body.iterchildren())
    text = lambda e: ''.join(t.text or '' for t in e.iter(qn('w:t')))
    is_caption = lambda e: e.tag == qn('w:p') and re.match(r'(Table \d|Table [0-9][a-c]|Figure \d)', text(e))
    # Format tables and record wide ones.
    wide_idx = []
    tables = {t._tbl: t for t in doc.tables}
    for i, e in enumerate(elems):
        if e.tag == qn('w:tbl'):
            ncols = len(e.find(qn('w:tblGrid')).findall(qn('w:gridCol')))
            wide = ncols >= WIDE_COLS
            format_table(tables[e], wide)
            if wide:
                wide_idx.append(i)
    # Captions and figures keep with the following element; centre figures.
    for par in doc.paragraphs:
        t = par.text
        if re.match(r'(Table \d|Table [0-9][a-c]|Figure \d)', t) or par._p.findall('.//' + qn('w:drawing')):
            par.paragraph_format.keep_with_next = True
            if par._p.findall('.//' + qn('w:drawing')):
                par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    # Keep short tables on one page and keep each table's lead-in paragraph with it.
    for i, e in enumerate(elems):
        if e.tag != qn('w:tbl'):
            continue
        rows = e.findall(qn('w:tr'))
        if len(rows) <= 15:
            for tr in rows[:-1]:
                for par in tr.iter(qn('w:p')):
                    pPr = par.find(qn('w:pPr'))
                    if pPr is None:
                        pPr = OxmlElement('w:pPr'); par.insert(0, pPr)
                    pPr.append(OxmlElement('w:keepNext'))
        if i > 0 and elems[i - 1].tag == qn('w:p'):
            pPr = elems[i - 1].find(qn('w:pPr'))
            if pPr is None:
                pPr = OxmlElement('w:pPr'); elems[i - 1].insert(0, pPr)
            pPr.append(OxmlElement('w:keepNext'))
    # Landscape ranges: from the caption (or S1 heading) to the table, merging close neighbours.
    ranges = []
    s1 = next((i for i, e in enumerate(elems) if e.tag == qn('w:p') and text(e).startswith('Supplementary Table S1')), None)
    for i in wide_idx:
        start = i
        while start - 1 >= 0 and elems[start - 1].tag == qn('w:p') and (is_caption(elems[start - 1]) or len(text(elems[start - 1]).split()) <= 12) and not (ranges and start - 1 <= ranges[-1][1]):
            start -= 1
            if is_caption(elems[start]):
                break
        if s1 is not None and i > s1 and (not ranges or ranges[-1][0] < s1):
            start = s1
        end = i
        if i + 1 < len(elems) and elems[i + 1].tag == qn('w:p') and text(elems[i + 1]).startswith('M1 = Matrix 1'):
            end = i + 1
        if ranges and all(elems[k].tag == qn('w:p') and (is_caption(elems[k]) or len(text(elems[k]).split()) <= 12) for k in range(ranges[-1][1] + 1, start)):
            ranges[-1][1] = end
        else:
            ranges.append([start, end])
    # Insert breaks (back to front so indices stay valid). The body-final sectPr stays portrait.
    final_sect = body.find(qn('w:sectPr'))
    for start, end in reversed(ranges):
        if all(x.tag in (qn('w:sectPr'), qn('w:bookmarkEnd')) for x in elems[end + 1:]):
            # Landscape until the end of the document: change the final section instead.
            pgSz = final_sect.find(qn('w:pgSz')); pgSz.set(qn('w:w'), '16838'); pgSz.set(qn('w:h'), '11906'); pgSz.set(qn('w:orient'), 'landscape')
        else:
            elems[end].addnext(section_break('landscape'))
        elems[start].addprevious(section_break('portrait'))
    # Continuous line numbering is required by the target journal for both blinded and unblinded files.
    for section in doc.sections:
        ln = OxmlElement('w:lnNumType')
        ln.set(qn('w:countBy'), '1')
        ln.set(qn('w:restart'), 'continuous')
        ln.set(qn('w:distance'), '360')
        section._sectPr.append(ln)
    doc.save(path)
    return len(ranges), len(wide_idx)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        ref = os.path.join(tmp, 'reference.docx'); md = os.path.join(tmp, 'manuscript.md')
        reference_docx(ref); prepare_markdown(SRC, md)
        subprocess.run(['pandoc', md, '-f', 'markdown-implicit_figures', '-t', 'docx', '--reference-doc', ref,
                        '--resource-path', PAPER_DIR, '-o', OUT], check=True)
    n_ranges, n_wide = postprocess(OUT)
    print(f'wrote {OUT}: {n_wide} wide tables in {n_ranges} landscape sections')
    if '--pdf' in sys.argv:
        subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', os.path.dirname(OUT) or '.', OUT],
                       check=True, capture_output=True)
        print('wrote', os.path.splitext(OUT)[0] + '.pdf')


if __name__ == '__main__':
    main()
