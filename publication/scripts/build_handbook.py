"""Build the full SGK Word edition from the same compiled sources as the website."""
import hashlib
import json
from pathlib import Path
import re

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_BREAK, WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / 'publication'
DATA = json.loads((PUB / 'build/content.json').read_text())
OUT = PUB / 'output'
OUT.mkdir(exist_ok=True)
DOC = Document()
sec = DOC.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
sec.top_margin = sec.bottom_margin = Inches(.7)
sec.left_margin = sec.right_margin = Inches(.75)
sec.header_distance = sec.footer_distance = Inches(.3)
sec.different_first_page_header_footer = True
normal = DOC.styles['Normal']
normal.font.name, normal.font.size = 'Arial', Pt(10.5)
normal.paragraph_format.line_spacing = 1.12
normal.paragraph_format.space_after = Pt(6)
for name,size in [('Title',32),('Subtitle',17),('Heading 1',22),('Heading 2',15),('Heading 3',12),('Heading 4',11)]:
    s=DOC.styles[name]; s.font.name='Arial'; s.font.size=Pt(size); s.font.color.rgb=RGBColor(0,0,0)
    s.paragraph_format.space_before=Pt(15);s.paragraph_format.space_after=Pt(7)
    if name.startswith('Heading'): s.paragraph_format.keep_with_next=True
    for border in s.element.xpath('.//w:pBdr'): border.getparent().remove(border)
for name in ['List Bullet','List Number']:
    DOC.styles[name].paragraph_format.space_after=Pt(4)
    DOC.styles[name].paragraph_format.line_spacing=1.1
header=sec.header.paragraphs[0]
header.text='SDLC GOVERNANCE KIT  |  '+DATA['version']
header.style=DOC.styles['Normal'];header.runs[0].font.size=Pt(8)
footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
r=footer.add_run('Publication review edition  •  ');r.font.size=Pt(8)
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');footer._p.append(field)
DOC.core_properties.title='SDLC Governance Kit — Complete Handbook'
DOC.core_properties.subject='Controlled governance guidance; publication review edition'
DOC.core_properties.author='Enterprise AI Manager'
DOC.core_properties.keywords='SGK, SDLC, governance, security, versioning, AI-assisted development'
BOOKMARK=0
def bookmark(p,name):
    global BOOKMARK
    BOOKMARK+=1
    a=OxmlElement('w:bookmarkStart');a.set(qn('w:id'),str(BOOKMARK));a.set(qn('w:name'),name)
    b=OxmlElement('w:bookmarkEnd');b.set(qn('w:id'),str(BOOKMARK))
    p._p.insert(0,a);p._p.append(b)
def anchor(s): return 'sgk_'+s.replace('-','_')
sources={c['source']:c['id'] for c in DATA['chapters']}
sources['docs/appendices/nist/README.md']='references'
external_sources={a['source']:a['url'] for a in DATA['appendices']}
def hyperlink(p,label,target,internal=False):
    h=OxmlElement('w:hyperlink')
    if internal:h.set(qn('w:anchor'),target)
    else:h.set(qn('r:id'),p.part.relate_to(target,RT.HYPERLINK,is_external=True))
    run=OxmlElement('w:r');props=OxmlElement('w:rPr');color=OxmlElement('w:color');color.set(qn('w:val'),'175878');props.append(color)
    underline=OxmlElement('w:u');underline.set(qn('w:val'),'single');props.append(underline);run.append(props)
    text=OxmlElement('w:t');text.text=label;run.append(text);h.append(run);p._p.append(h)
def plain(tokens):
    return ''.join(plain(t.get('tokens',[])) if t.get('tokens') else t.get('text',t.get('raw','')) for t in tokens)
def inline(p,tokens,source,bold=False,italic=False):
    for t in tokens:
        typ=t['type']
        if typ in ['strong','em','del']:
            inline(p,t.get('tokens',[]),source,bold or typ=='strong',italic or typ=='em')
        elif typ=='link':
            href=t['href'];label=plain(t.get('tokens',[])) or href
            if not re.match(r'^(https?:|mailto:)',href):
                dest=(ROOT/source).parent / href.split('#')[0]
                try: resolved=dest.resolve().relative_to(ROOT).as_posix()
                except ValueError: resolved=''
                if resolved in external_sources:hyperlink(p,label,external_sources[resolved])
                elif resolved in sources:hyperlink(p,label,anchor(sources[resolved]),True)
                else:hyperlink(p,label,'https://github.com/dpiersol/sdlc-governance-kit/blob/codex/sgk-security-privacy-review/'+resolved)
            else:hyperlink(p,label,href)
        elif typ=='br':p.add_run().add_break()
        elif t.get('tokens'):inline(p,t['tokens'],source,bold,italic)
        else:
            r=p.add_run(t.get('text',''));r.bold=bold;r.italic=italic
            if typ=='codespan':r.font.name='Courier New';r.font.size=Pt(9)
def table(tokens,source):
    rows=[tokens['header']]+tokens['rows'];n=len(rows[0]);tb=DOC.add_table(rows=0,cols=n);tb.autofit=False
    for c in tb.columns:c.width=Inches(7/n)
    for i,cells in enumerate(rows):
        row=tb.add_row()
        row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
        for j,cell in enumerate(cells):
            target=row.cells[j];target.width=Inches(7/n);p=target.paragraphs[0]
            p.paragraph_format.space_after=Pt(4);p.paragraph_format.space_before=Pt(4)
            inline(p,cell['tokens'],source,bold=i==0)
            for r in p.runs:r.font.size=Pt(8.5 if n>4 else 9.5)
            pr=target._tc.get_or_add_tcPr();borders=OxmlElement('w:tcBorders')
            for edge in ['top','left','bottom','right']:
                el=OxmlElement('w:'+edge);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'4');el.set(qn('w:color'),'D5DCE1');borders.append(el)
            pr.append(borders)
            if i==0:
                sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'EDF1F4');pr.append(sh)
        if i==0:
            repeat=OxmlElement('w:tblHeader');row._tr.get_or_add_trPr().append(repeat)
    DOC.add_paragraph().paragraph_format.space_after=Pt(0)
def blocks(tokens,source,depth=0):
    for t in tokens:
        typ=t['type']
        if typ in ['space','hr']:continue
        if typ=='heading':
            if t['depth']==1:continue
            p=DOC.add_paragraph(style='Heading '+str(min(t['depth'],4)));inline(p,t['tokens'],source)
        elif typ in ['paragraph','text']:
            p=DOC.add_paragraph();inline(p,t.get('tokens',[t]),source)
        elif typ=='list':
            for i,item in enumerate(t['items']):
                first=True
                for part in item['tokens']:
                    if part['type']=='list':blocks([part],source,depth+1);continue
                    if part['type'] in ['space','checkbox']:continue
                    p=DOC.add_paragraph(style='Normal' if t['ordered'] or item.get('task') or not first else 'List Bullet')
                    p.paragraph_format.left_indent=Inches(.25+depth*.2)
                    if t['ordered'] and first:
                        p.paragraph_format.first_line_indent=Inches(-.2)
                        p.add_run(str((t.get('start') or 1)+i)+'. ')
                    if item.get('task') and first:p.add_run('☐ ' if not item.get('checked') else '☑ ')
                    inline(p,part.get('tokens',[part]),source)
                    first=False
        elif typ=='table':table(t,source)
        elif typ=='code':
            for line in t['text'].splitlines():
                p=DOC.add_paragraph();p.paragraph_format.space_after=Pt(0);p.paragraph_format.line_spacing=1
                r=p.add_run(line);r.font.name='Courier New';r.font.size=Pt(8)
        elif typ=='blockquote':blocks(t['tokens'],source,depth)
        elif typ=='html':DOC.add_paragraph(t.get('text',''))
        else:raise ValueError('Unhandled Markdown token '+typ)
def chapter(title,id):
    p=DOC.add_paragraph(title,style='Heading 1');p.paragraph_format.page_break_before=True;bookmark(p,anchor(id))
    p=DOC.add_paragraph();p.paragraph_format.space_after=Pt(10);hyperlink(p,'Back to contents','sgk_contents',True)

# Cover and contents are intentionally restrained for a governing manual.
DOC.add_paragraph('GOVERNANCE GUIDANCE',style='Subtitle')
p=DOC.add_paragraph('SDLC\nGovernance Kit',style='Title');p.paragraph_format.space_before=Pt(80)
DOC.add_paragraph('Complete handbook',style='Subtitle')
DOC.add_paragraph('Human-led, AI-assisted software development')
DOC.add_paragraph('Content version '+DATA['version']+'\nSeptember 11, 2026')
DOC.add_paragraph('Owner and approval authority\nEnterprise AI Manager')
p=DOC.add_paragraph('PUBLICATION REVIEW EDITION');p.paragraph_format.space_before=Pt(45);p.runs[0].bold=True
DOC.add_paragraph('For controlled review and distribution preparation. Formal City adoption and exact-release authorization are separate recorded decisions.')
p=DOC.add_paragraph('Contents',style='Heading 1');p.paragraph_format.page_break_before=True;bookmark(p,'sgk_contents')
DOC.add_paragraph('Select a title to jump to that chapter. The Word navigation pane also follows the heading structure. The subject index provides topic-to-chapter links.')
ordered=[c for c in DATA['chapters'] if c['id']!='bibliography']+[{'id':'index','title':'Subject index'},{'id':'bibliography','title':'Source bibliography'}]
for c in ordered:
    p=DOC.add_paragraph();p.paragraph_format.space_after=Pt(5);hyperlink(p,c['title'],anchor(c['id']),True)
for c in DATA['chapters']:
    if c['id']=='bibliography':continue
    chapter(c['title'],c['id']);blocks(c['tokens'],c['source'])
chapter('Subject index','index')
DOC.add_paragraph('Alphabetical topic index. Links identify the governing chapter; use document search for every occurrence. External publications are available through the reference links.')
titles={c['id']:c['title'] for c in ordered}
for term,ids in DATA['subjectIndex'].items():
    p=DOC.add_paragraph();p.add_run(term+' — ').bold=True
    for i,id in enumerate(ids):
        if i:p.add_run('; ')
        hyperlink(p,titles[id],anchor(id),True)
c=next(c for c in DATA['chapters'] if c['id']=='bibliography')
chapter(c['title'],c['id']);blocks(c['tokens'],c['source'])
path=OUT/'SGK-1.0-Handbook.docx';DOC.save(path)
print(json.dumps({'output':str(path),'bytes':path.stat().st_size,'chapters':len(DATA['chapters']),'embeddedExternalPublications':0}))
