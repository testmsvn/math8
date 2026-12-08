"""Render the original Word files, retaining diagrams that HTML conversion can omit."""
from pathlib import Path
import concurrent.futures,subprocess,json
import pymupdf as fitz
R=Path(__file__).resolve().parents[1];D=R/'data/rebuild-40'
def run(d):
 try:
  f=d/'source.doc' if (d/'source.doc').exists() else d/'source.docx'
  if not (d/'source.pdf').exists():
   p=subprocess.run(['libreoffice',f'-env:UserInstallation=file:///tmp/math8-pdf-{d.name}','--headless','--convert-to','pdf','--outdir',str(d),str(f)],capture_output=True,timeout=150)
   assert (d/'source.pdf').exists(),p.stderr
  doc=fitz.open(d/'source.pdf');lines=[]
  for pi,page in enumerate(doc):
   for b in page.get_text('dict')['blocks']:
    for l in b.get('lines',[]):lines.append({'page':pi,'bbox':l['bbox'],'text':''.join(s['text'] for s in l['spans'])})
  (d/'pdf-lines.json').write_text(json.dumps(lines,ensure_ascii=False,indent=2));print(d.name,len(doc),'pages',flush=True)
 except Exception as e:print(d.name,'ERROR',str(e),flush=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:list(ex.map(run,sorted(x for x in D.glob('R*') if (x/'blocks.json').exists())))
