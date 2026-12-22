"""Finalize the SGK PDF without embedding external reference publications."""
from pathlib import Path
import sys,json
from pypdf import PdfReader,PdfWriter
ROOT=Path(__file__).resolve().parents[2]
source=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'publication/qa/word-links/SGK-1.0-Handbook.pdf'
output=ROOT/'publication/output/SGK-1.0-Handbook.pdf'
reader=PdfReader(source);writer=PdfWriter();writer.clone_document_from_reader(reader)
writer.add_metadata({'/Title':'SDLC Governance Kit Complete Handbook','/Author':'Enterprise AI Manager','/Subject':'Publication review edition with external reference links'})
with output.open('wb') as stream:writer.write(stream)
print(json.dumps({'output':str(output),'pages':len(writer.pages),'embeddedExternalPublications':0,'bytes':output.stat().st_size}))
