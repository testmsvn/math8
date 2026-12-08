import concurrent.futures,json,subprocess,re
from pathlib import Path
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1]
def blocks_of(root):
 for e in root.children:
  if not getattr(e,'name',None):continue
  if e.name in ['p','table','h1','h2','h3','h4','h5','h6']:yield e
  elif e.name not in ['script','style','meta','link']:yield from blocks_of(e)
def convert(s):
 folder=R/'data/hk2-word'/s['id']/'html';folder.mkdir(exist_ok=True)
 if not (folder/'source.html').exists():
  r=subprocess.run(['libreoffice',f'-env:UserInstallation=file:///tmp/math8-lo-{s["id"]}','--headless','--convert-to','html','--outdir',str(folder),str(R/s['file'])],capture_output=True,text=True,timeout=150)
  assert (folder/'source.html').exists(),r.stderr+r.stdout
 soup=BeautifulSoup((folder/'source.html').read_text(),'html.parser')
 # Direct block index retained for manual structural review; never treat matrix questions as exam questions.
 blocks=list(blocks_of(soup.body))
 indexed=[{'index':i,'tag':el.name,'text':re.sub(r'\s+',' ',el.get_text(' ',strip=True)),'images':len(el.find_all('img'))} for i,el in enumerate(blocks)]
 (folder.parent/'blocks.json').write_text(json.dumps(indexed,ensure_ascii=False,indent=2))
 print(s['id'],len(blocks), 'blocks',flush=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(convert,json.loads((R/'data/hk2-word/sources.json').read_text())))
