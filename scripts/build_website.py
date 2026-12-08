"""Build a directly openable offline HTML app with all bank content and page images."""
import base64,io,json,re
from pathlib import Path
import requests
from PIL import Image
R=Path(__file__).resolve().parents[1];V=R/'vendor';V.mkdir(exist_ok=True)
def download(name,url):
 p=V/name
 if not p.exists():
  r=requests.get(url,timeout=60);r.raise_for_status();p.write_bytes(r.content)
 return p
base='https://cdn.jsdelivr.net/npm/katex@0.16.22/dist/'
js=download('katex.min.js',base+'katex.min.js').read_text()
css=download('katex.min.css',base+'katex.min.css').read_text()
def font(m):
 name=m[1];p=download(Path(name).name,base+name)
 mime='font/woff2' if name.endswith('woff2') else 'font/woff' if name.endswith('woff') else 'font/ttf'
 return 'url(data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()+')'
css=re.sub(r'url\((fonts/[^)]+)\)',font,css)
download('KaTeX-LICENSE.txt','https://cdn.jsdelivr.net/npm/katex@0.16.22/LICENSE')
bank=json.loads((R/'data/question-bank.json').read_text());assets={}
paths={a['path'] for q in bank['questions'] for a in q['assets']}|{p for q in bank['questions'] for p in q['explanation']['images']}
paths|={p for q in bank['questions'] for p in q.get('inline_assets',[])}
paths|={p for e in bank['exams'] for p in e.get('explanation',{}).get('inline_assets',[])}
paths|={p for q in bank['questions'] for p in q.get('explanation',{}).get('inline_assets',[])}
cache=R/'.cache/website-assets';cache.mkdir(exist_ok=True,parents=True)
import hashlib
for path in sorted(paths):
 key=hashlib.sha256((R/path).read_bytes()).hexdigest();cached=cache/(key+'.txt')
 if cached.exists():assets[path]=cached.read_text();continue
 with Image.open(R/path) as img:
  out=io.BytesIO();img.convert('RGBA').save(out,format='WEBP',lossless=True,method=4) if '/W2-' in path or '/R1-' in path or '/R2-' in path else img.convert('RGB').save(out,format='WEBP',quality=88,method=4)
  assets[path]='data:image/webp;base64,'+base64.b64encode(out.getvalue()).decode()
  cached.write_text(assets[path])
def safe(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
template=(R/'web/app.html').read_text()
for token,value in [('/*KATEX_CSS*/',css),('/*KATEX_JS*/',js),('/*APP_CSS*/',(R/'web/style.css').read_text()),('/*APP_JS*/',(R/'web/app.js').read_text()),('__BANK_JSON__',safe(bank)),('__ASSET_JSON__',safe(assets))]:template=template.replace(token,value)
(R/'index.html').write_text(template)
print(f'Built index.html: {len(template.encode())/1024/1024:.1f} MiB; {len(bank["questions"])} questions; {len(assets)} embedded images')
