"""Check source coverage, navigation and all-page layout bounds; prepare QA sheets."""
from pathlib import Path
import json,re,zipfile,hashlib,shutil
from lxml import etree
from PIL import Image,ImageOps,ImageDraw
from pypdf import PdfReader
import pdfplumber
import pypdfium2 as pdfium
ROOT=Path(__file__).resolve().parents[2];PUB=ROOT/'publication'
data=json.loads((PUB/'build/content.json').read_text())
docx=PUB/'output/SGK-1.0-Handbook.docx';pdf=PUB/'output/SGK-1.0-Handbook.pdf'
with zipfile.ZipFile(docx) as z:xml=etree.fromstring(z.read('word/document.xml'))
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
bookmarks=xml.xpath('//w:bookmarkStart/@w:name',namespaces=ns);anchors=xml.xpath('//w:hyperlink/@w:anchor',namespaces=ns)
assert len(set(bookmarks))==len(bookmarks)
assert not set(anchors)-set(bookmarks),set(anchors)-set(bookmarks)
assert len(anchors)>100
assert not xml.xpath('//w:p[normalize-space(.)="☐" or normalize-space(.)="☑"]',namespaces=ns), 'Empty duplicated task checkboxes'
text=' '.join(xml.xpath('//w:t/text()',namespaces=ns))
coverage=[]
def normalize(s):return re.sub(r'[^a-z0-9]','',s.lower())
norm=normalize(text)
def leaves(tokens):
 for t in tokens:
  if t['type']=='heading' and t.get('depth')==1:continue
  if t.get('tokens'):yield from leaves(t['tokens'])
  elif t['type']=='list':
   for item in t['items']:yield from leaves(item['tokens'])
  elif t['type']=='table':
   for row in [t['header']]+t['rows']:
    for cell in row:yield from leaves(cell['tokens'])
  elif 'text' in t:yield t['text']
for c in data['chapters']:
 missing=[part for part in leaves(c['tokens']) if len(normalize(part))>8 and normalize(part) not in norm]
 assert not missing,(c['id'],missing[:3])
 coverage.append(c['id'])
reader=PdfReader(pdf);refs={p.indirect_reference.idnum for p in reader.pages};links=0
for page in reader.pages:
 for ref in page.get('/Annots',[]):
  a=ref.get_object();dest=a.get('/Dest')
  action=a.get('/A')
  if action and action.get('/S')=='/GoTo':dest=action.get('/D')
  if dest and isinstance(dest,list):assert dest[0].idnum in refs;links+=1
assert links>100
bounds=[]
with pdfplumber.open(pdf) as document:
 for i,p in enumerate(document.pages):
  bad=[c for c in p.chars if c.get('text','').strip() and (c['x0']<-.5 or c['x1']>p.width+.5 or c['top']<-.5 or c['bottom']>p.height+.5)]
  if bad:bounds.append({'page':i+1,'count':len(bad)})
assert not bounds,bounds
assert not reader.attachments, 'External files must not be embedded'
assert len(reader.pages)<150, 'Unexpected reproduced external publications'
out=PUB/'qa/sheets';out.mkdir(exist_ok=True)
for base in range(1,len(reader.pages)+1,16):
 sheet=Image.new('RGB',(2200,3000),'#d9dde0');draw=ImageDraw.Draw(sheet)
 for k,n in enumerate(range(base,min(base+16,len(reader.pages)+1))):
  im=Image.open(PUB/f'qa/word-links/page-{n}.png');thumb=ImageOps.contain(im,(530,710))
  x=(k%4)*550+10;y=(k//4)*750+25;sheet.paste(thumb,(x,y));draw.text((x,y-20),f'Page {n}',fill='black')
 sheet.save(out/f'sheet-{base:03}.png')
vector=pdfium.PdfDocument(str(pdf))
for n in [1,2,25,40,60,75,90,len(reader.pages)]:
 if n<=len(vector):vector[n-1].render(scale=2).to_pil().save(PUB/f'qa/pdf-page-{n}.png')
report={'version':data['version'],'chaptersCovered':coverage,'wordInternalLinks':len(anchors),'pdfInternalLinks':links,'pages':len(reader.pages),'embeddedExternalPublications':0,'offPageText':bounds,'files':[{ 'name':f.name,'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in [docx,pdf]]}
(PUB/'build/artifact-validation.json').write_text(json.dumps(report,indent=2))
# Promote only the verified handbook bytes into the website download directory.
for f in [docx,pdf]:shutil.copy2(f,PUB/'site/public/downloads'/f.name)
print(json.dumps(report,indent=2))
