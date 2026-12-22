from pathlib import Path
import re

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


SOURCE = Path('/Users/e25347/.codex/attachments/3ee59840-5dce-4069-a08b-b3e72a4d7157/pasted-text.txt')
OUTPUT = Path('/Users/e25347/Software Development Lifecycle and Delivery Governance Framework./SDLC & Deliverance Governance Framework.docx')

NAVY = '17365D'
BLUE = '2E74B5'
SLATE = '40566F'
MUTED = '64748B'
LIGHT = 'E8EEF5'
PALE = 'F5F7FA'
WHITE = 'FFFFFF'


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tc_pr.append(shd)
    shd.set(qn('w:fill'), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.find(qn('w:tcMar'))
    if tc_mar is None:
        tc_mar = OxmlElement('w:tcMar')
        tc_pr.append(tc_mar)
    for side, value in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tc_mar.find(qn(f'w:{side}'))
        if node is None:
            node = OxmlElement(f'w:{side}')
            tc_mar.append(node)
        node.set(qn('w:w'), str(value))
        node.set(qn('w:type'), 'dxa')


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement('w:tblHeader')
    tbl_header.set(qn('w:val'), 'true')
    tr_pr.append(tbl_header)


def set_table_geometry(table, widths_dxa):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn('w:tblW'))
    if tbl_w is None:
        tbl_w = OxmlElement('w:tblW')
        tbl_pr.append(tbl_w)
    tbl_w.set(qn('w:w'), str(sum(widths_dxa)))
    tbl_w.set(qn('w:type'), 'dxa')
    tbl_ind = tbl_pr.find(qn('w:tblInd'))
    if tbl_ind is None:
        tbl_ind = OxmlElement('w:tblInd')
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn('w:w'), '120')
    tbl_ind.set(qn('w:type'), 'dxa')
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths_dxa:
        col = OxmlElement('w:gridCol')
        col.set(qn('w:w'), str(width))
        grid.append(col)
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            tc_w = cell._tc.get_or_add_tcPr().find(qn('w:tcW'))
            if tc_w is None:
                tc_w = OxmlElement('w:tcW')
                cell._tc.get_or_add_tcPr().append(tc_w)
            tc_w.set(qn('w:w'), str(widths_dxa[idx]))
            tc_w.set(qn('w:type'), 'dxa')
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def set_font(run, size=None, bold=None, italic=None, color=None, name='Aptos'):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn('w:ascii'), name)
    run._element.get_or_add_rPr().rFonts.set(qn('w:hAnsi'), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def add_inline(paragraph, text, *, size=None, color=None, bold_default=False, italic_default=False):
    parts = re.split(r'(\*\*.*?\*\*|\*.*?\*)', text)
    for part in parts:
        if not part:
            continue
        bold = bold_default
        italic = italic_default
        value = part
        if part.startswith('**') and part.endswith('**'):
            value = part[2:-2]
            bold = True
        elif part.startswith('*') and part.endswith('*'):
            value = part[1:-1]
            italic = True
        run = paragraph.add_run(value)
        set_font(run, size=size, color=color, bold=bold, italic=italic)


def add_page_field(paragraph):
    run = paragraph.add_run()
    begin = OxmlElement('w:fldChar')
    begin.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = ' PAGE '
    separate = OxmlElement('w:fldChar')
    separate.set(qn('w:fldCharType'), 'separate')
    display = OxmlElement('w:t')
    display.text = '1'
    end = OxmlElement('w:fldChar')
    end.set(qn('w:fldCharType'), 'end')
    run._r.extend([begin, instr, separate, display, end])


def add_static_toc(doc):
    entries = [
        ('1. Purpose', 3),
        ('2. Core Operating Model', 3),
        ('3. Project Constitution', 4),
        ('4. Phase 1 - Idea and Discovery', 5),
        ('5. Phase 2 - Product Definition', 6),
        ('6. Phase 3 - Architecture and Governance', 7),
        ('7. Phase 4 - Development Planning', 8),
        ('8. Phase 5 - Sprint Handoff', 8),
        ('9. Phase 6 - Development', 9),
        ('10. Phase 7 - Specialist Review', 9),
        ('11. Phase 8 - Prototype', 12),
        ('12. Phase 9 - Production Readiness', 12),
        ('13. Phase 10 - Release', 13),
        ('14. Phase 11 - Production Operations', 14),
        ('15. Post-Production Work Streams', 14),
        ('16. Feedback Loops', 16),
        ('17. Artifact Hierarchy', 16),
        ('18. Authority Model', 17),
        ('19. Governing Principle', 17),
    ]
    for label, page in entries:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.tab_stops.add_tab_stop(
            Inches(6.35), alignment=WD_TAB_ALIGNMENT.RIGHT, leader=WD_TAB_LEADER.DOTS
        )
        run = p.add_run(f'{label}\t{page}')
        set_font(run, size=10.5, color='243447')


def configure_styles(doc):
    styles = doc.styles
    normal = styles['Normal']
    normal.font.name = 'Aptos'
    normal._element.rPr.rFonts.set(qn('w:ascii'), 'Aptos')
    normal._element.rPr.rFonts.set(qn('w:hAnsi'), 'Aptos')
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor.from_string('243447')
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.17

    specs = {
        'Heading 1': (16, NAVY, 18, 8),
        'Heading 2': (13, BLUE, 14, 7),
        'Heading 3': (11.5, SLATE, 10, 5),
    }
    for name, (size, color, before, after) in specs.items():
        style = styles[name]
        style.font.name = 'Aptos Display'
        style._element.rPr.rFonts.set(qn('w:ascii'), 'Aptos Display')
        style._element.rPr.rFonts.set(qn('w:hAnsi'), 'Aptos Display')
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    for name in ['List Bullet', 'List Number']:
        style = styles[name]
        style.font.name = 'Aptos'
        style.font.size = Pt(10.5)
        style.paragraph_format.left_indent = Inches(0.375)
        style.paragraph_format.first_line_indent = Inches(-0.188)
        style.paragraph_format.space_after = Pt(4)
        style.paragraph_format.line_spacing = 1.25

    if 'Governance Quote' not in styles:
        quote = styles.add_style('Governance Quote', WD_STYLE_TYPE.PARAGRAPH)
    else:
        quote = styles['Governance Quote']
    quote.font.name = 'Aptos'
    quote.font.size = Pt(11)
    quote.font.italic = True
    quote.font.color.rgb = RGBColor.from_string(NAVY)
    quote.paragraph_format.left_indent = Inches(0.25)
    quote.paragraph_format.right_indent = Inches(0.25)
    quote.paragraph_format.space_before = Pt(6)
    quote.paragraph_format.space_after = Pt(8)


def add_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(4)
    run = p.add_run('SDLC & Deliverance Governance Framework  |  ')
    set_font(run, size=8.5, color=MUTED)
    add_page_field(p)
    for r in p.runs:
        if r is not run:
            set_font(r, size=8.5, color=MUTED)


def add_header(section):
    header = section.header
    p = header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run('GOVERNANCE FRAMEWORK')
    set_font(run, size=8, bold=True, color=MUTED)


def add_cover(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(112)
    p.paragraph_format.space_after = Pt(12)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('GOVERNANCE & DELIVERY')
    set_font(run, size=10, bold=True, color=BLUE)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run('SDLC & Deliverance\nGovernance Framework')
    set_font(run, size=28, bold=True, color=NAVY, name='Aptos Display')

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(24)
    run = p.add_run('AI-Assisted Software Development Lifecycle Framework')
    set_font(run, size=13, color=SLATE)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(36)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run('A technology-neutral operating model for controlled product delivery, specialist assurance, release, and continuous evolution.')
    set_font(run, size=10.5, italic=True, color=MUTED)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(54)
    run = p.add_run('Framework Edition 1.0')
    set_font(run, size=9, bold=True, color=MUTED)


def parse_markdown(doc, lines):
    i = 0
    seen_source_title = False
    while i < len(lines):
        raw = lines[i].rstrip()
        stripped = raw.strip()
        if not stripped or stripped == '---':
            i += 1
            continue
        if stripped.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:\-\|]+\|$', lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip('|').split('|')]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            table = doc.add_table(rows=1, cols=len(headers))
            table.style = 'Table Grid'
            for c, value in zip(table.rows[0].cells, headers):
                set_cell_shading(c, LIGHT)
                p = c.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                add_inline(p, value, size=9.5, color=NAVY, bold_default=True)
            for row_data in rows:
                cells = table.add_row().cells
                for c, value in zip(cells, row_data):
                    p = c.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    add_inline(p, value, size=9.2, color='243447')
            set_repeat_table_header(table.rows[0])
            widths = [2500, 6860] if len(headers) == 2 else [9360 // len(headers)] * len(headers)
            set_table_geometry(table, widths)
            after = doc.add_paragraph()
            after.paragraph_format.space_after = Pt(3)
            continue
        heading = re.match(r'^(#{1,4})\s+(.*)$', stripped)
        if heading:
            level = len(heading.group(1))
            text = heading.group(2)
            if level == 1 and not seen_source_title:
                seen_source_title = True
                i += 1
                continue
            # The source uses both ## and ### for peer subsection labels. Normalize
            # them to Heading 2 so the document has a valid, accessible hierarchy.
            style_level = 1 if level == 1 else 2
            p = doc.add_paragraph(style=f'Heading {style_level}')
            add_inline(p, text)
            i += 1
            continue
        if stripped.startswith('>'):
            p = doc.add_paragraph(style='Governance Quote')
            add_inline(p, stripped[1:].strip(), size=11, color=NAVY)
            i += 1
            continue
        bullet = re.match(r'^\*\s+(.*)$', stripped)
        if bullet:
            p = doc.add_paragraph(style='List Bullet')
            add_inline(p, bullet.group(1))
            i += 1
            continue
        numbered = re.match(r'^\d+\.\s+(.*)$', stripped)
        if numbered:
            p = doc.add_paragraph(style='List Number')
            add_inline(p, numbered.group(1))
            i += 1
            continue
        para_parts = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if not nxt or nxt == '---' or re.match(r'^(#{1,4})\s+', nxt) or nxt.startswith('>') or re.match(r'^\*\s+', nxt) or re.match(r'^\d+\.\s+', nxt) or nxt.startswith('|'):
                break
            para_parts.append(nxt)
            i += 1
        p = doc.add_paragraph()
        add_inline(p, ' '.join(para_parts))


def main():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)
    configure_styles(doc)
    add_header(section)
    add_footer(section)
    add_cover(doc)

    doc.add_page_break()
    p = doc.add_paragraph(style='Heading 1')
    add_inline(p, 'Contents')
    p.paragraph_format.space_before = Pt(12)
    add_static_toc(doc)
    doc.add_page_break()

    lines = SOURCE.read_text(encoding='utf-8').splitlines()
    parse_markdown(doc, lines)

    settings = doc.settings._element
    update = settings.find(qn('w:updateFields'))
    if update is None:
        update = OxmlElement('w:updateFields')
        settings.append(update)
    update.set(qn('w:val'), 'true')

    props = doc.core_properties
    props.title = 'SDLC & Deliverance Governance Framework'
    props.subject = 'AI-Assisted Software Development Lifecycle and Delivery Governance'
    props.keywords = 'SDLC, governance, software delivery, AI-assisted development'
    props.author = 'OpenAI Codex'
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == '__main__':
    main()
