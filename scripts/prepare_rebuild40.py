"""Stage original Word exam/marking-guide candidates without changing the live bank."""
import concurrent.futures,hashlib,json,re,zipfile,io,subprocess
from pathlib import Path
from datetime import datetime,timezone
import requests
from bs4 import BeautifulSoup
from convert_hk2_word import blocks_of
R=Path(__file__).resolve().parents[1];D=R/'data/rebuild-40'
def stage(s):
 folder=D/s['id'];folder.mkdir(exist_ok=True)
 f=folder/'source.doc' if (folder/'source.doc').exists() else folder/'source.docx'
 if not f.exists():
  r=requests.get(s['word_urls'][0],timeout=90);r.raise_for_status();f.write_bytes(r.content)
 if f.read_bytes().startswith(bytes.fromhex('d0cf11e0a1b11ae1')):
  new=folder/'source.doc';f.rename(new);f=new;text='Legacy Microsoft Word binary document'
 else:
  with zipfile.ZipFile(f) as z:
   xml=z.read('word/document.xml');text=BeautifulSoup(xml,'xml').get_text(' ',strip=True)
 s.update(file=str(f.relative_to(R)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),download_url=s['word_urls'][0],downloaded_at=datetime.now(timezone.utc).isoformat(),format=f.suffix[1:])
 (folder/'word-text.txt').write_text(text)
 dest=folder/'html';dest.mkdir(exist_ok=True)
 if not (dest/'source.html').exists():
  proc=subprocess.run(['libreoffice',f'-env:UserInstallation=file:///tmp/math8-rebuild-{s["id"]}','--headless','--convert-to','html','--outdir',str(dest),str(f)],capture_output=True,timeout=180)
  assert (dest/'source.html').exists(),proc.stderr
 soup=BeautifulSoup((dest/'source.html').read_text(),'html.parser');blocks=list(blocks_of(soup.body))
 indexed=[{'index':i,'tag':el.name,'text':re.sub(r'\s+',' ',el.get_text(' ',strip=True)),'images':len(el.find_all('img'))} for i,el in enumerate(blocks)]
 (folder/'blocks.json').write_text(json.dumps(indexed,ensure_ascii=False,indent=2))
 print(s['id'],len(blocks),s['title'],flush=True);return s
if __name__=='__main__':
 cs=json.loads((D/'candidates.json').read_text());items=[]
 for t in [1,2]:
  rows=[x for x in cs if x['term']==t and not any(w in x['title'] for w in ['tham khảo','đề nghị','2022','2021','2020','2025 – 2026'])]
  rows.sort(key=lambda x:('phòng GD' not in x['title'],x['title'].split('năm')[-1][:12]))
  rows=rows[:32 if t==1 else 29]
  for i,s in enumerate(rows,1):s['id']=f'R{t}-{i:02}';items.append(s)
 def safe(s):
  try:return stage(s)
  except Exception as e:print(s['id'],'ERROR',str(e),flush=True);return dict(s,error=str(e))
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:results=list(ex.map(safe,items))
 (D/'staged-sources.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
