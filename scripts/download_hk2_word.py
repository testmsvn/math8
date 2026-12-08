"""Download 30 actual DOCX school papers, with paired publisher PDFs for visual checks."""
import concurrent.futures,hashlib,json,re,io,zipfile
from datetime import datetime,timezone
from pathlib import Path
import requests
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1];D=R/'data/hk2-word';D.mkdir(exist_ok=True,parents=True)
def get(u):
 r=requests.get(u,timeout=60);r.raise_for_status();return r
if (D/'sources.json').exists():
 existing=json.loads((D/'sources.json').read_text());assert len(existing)==30
 for source in existing:
  assert hashlib.sha256((R/source['file']).read_bytes()).hexdigest()==source['sha256']
 print('Existing 30-DOCX snapshot verified; no overwrite.');raise SystemExit
candidates={}
for page in range(1,7):
 u='https://thcs.toanmath.com/de-thi-hk2-toan-8'+('' if page==1 else '/page/'+str(page))
 for a in BeautifulSoup(get(u).text,'html.parser').select('h3 a'):
  title=a.get_text(' ',strip=True)
  if title.startswith('Đề ') and 'Toán 8' in title:candidates.setdefault(a['href'],title)
def inspect(item):
 u,title=item;html=get(u).text;soup=BeautifulSoup(html,'html.parser')
 words=[a['href'] for a in soup.select('a[href]') if re.search(r'\.docx(?:$|\?)',a['href'],re.I)]
 pdfs=list(dict.fromkeys(re.findall(r'https://[^\s<>"\'&=]+\.pdf',html)))
 return dict(title=title,article_url=u,word_url=words[0] if words else None,pdf_url=pdfs[0] if pdfs else None)
items=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
 for item in pool.map(inspect,candidates.items()):
  if item['word_url']:items.append(item)
(D/'candidates.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
print('Found',len(items),'direct Word sources',flush=True)
sources=[];errors=[]
for item in items:
 if len(sources)>=30:break
 try:
  data=get(item['word_url']).content
  with zipfile.ZipFile(io.BytesIO(data)) as z:
   assert 'word/document.xml' in z.namelist()
   xml=z.read('word/document.xml')
  sha=hashlib.sha256(data).hexdigest()
  if any(s['sha256']==sha for s in sources):continue
  sid=f'W2-{len(sources)+1:02}';folder=D/sid;folder.mkdir(exist_ok=True)
  f=folder/'source.docx';f.write_bytes(data)
  source=dict(id=sid,term=2,title=item['title'],article_url=item['article_url'],download_url=item['word_url'],file=str(f.relative_to(R)),format='docx',sha256=sha,downloaded_at=datetime.now(timezone.utc).isoformat(),has_omml=b'oMath' in xml,has_ole=b'OLEObject' in xml,pdf_url=item['pdf_url'])
  if item['pdf_url']:
   pdf=get(item['pdf_url']).content
   if pdf.startswith(b'%PDF'):
    p=folder/'reference.pdf';p.write_bytes(pdf);source['reference_pdf']=str(p.relative_to(R));source['reference_pdf_sha256']=hashlib.sha256(pdf).hexdigest()
  sources.append(source);print(sid,source['title'],len(data),'bytes',flush=True)
 except Exception as e:errors.append({'url':item['word_url'],'error':str(e)})
assert len(sources)==30,len(sources)
(D/'sources.json').write_text(json.dumps(sources,ensure_ascii=False,indent=2));(D/'download-errors.json').write_text(json.dumps(errors,ensure_ascii=False,indent=2))
