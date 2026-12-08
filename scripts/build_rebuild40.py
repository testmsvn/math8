"""Build a replacement bank from reviewed Word exam/guide pairs. No OCR or generated answers."""
import json,re,copy,unicodedata,hashlib
from pathlib import Path
from collections import defaultdict
from bs4 import BeautifulSoup,NavigableString
from PIL import Image,ImageChops,ImageDraw
import pymupdf as fitz
from convert_hk2_word import blocks_of
from rebuild40_spec import SPECS,EXCLUDED
R=Path(__file__).resolve().parents[1];D=R/'data/rebuild-40'
def plain(e):return re.sub(r'\s+',' ',unicodedata.normalize('NFC',e.get_text(' ',strip=True))).strip()
def label(t):
 m=re.match(r'^(C\s*âu|B\s*ài|Bà\s*i)\s*(\d[\d\s]*)(?=[.: (])',unicodedata.normalize('NFC',t).strip(),re.I)
 return (re.sub(r'\s+','',m[1]),int(re.sub(r'\s+','',m[2]))) if m else None
def score(t):
 m=re.search(r'\(\s*(\d(?:[\d\s]*[.,][\d\s]+)?)\s*(?:điể?m|đ)',t,re.I)
 return float(re.sub(r'\s+','',m[1]).replace(',','.')) if m else None
ALLOWED={'p','div','span','b','strong','i','em','u','sub','sup','br','table','tr','td','th','thead','tbody','tfoot','ol','ul','li','img','h1','h2','h3','h4'}
def sanitize(nodes,sid):
 soup=BeautifulSoup(''.join(map(str,nodes)),'html.parser');refs=[];folder=D/sid/'html'
 for e in list(soup.find_all(True)):
  if e.name in ['script','style','object','embed','iframe','link','meta']:e.decompose();continue
  if e.name not in ALLOWED:e.unwrap();continue
  old=dict(e.attrs);e.attrs={}
  if e.name=='img':
   src=(folder/old.get('src','')).resolve();assert src.is_relative_to(folder.resolve()) and src.is_file(),src
   dest=R/'data/assets'/sid/(src.stem+'.png');dest.parent.mkdir(exist_ok=True,parents=True)
   if not dest.exists():
    with Image.open(src) as im:im.convert('RGBA').save(dest)
   ref=str(dest.relative_to(R));refs.append(ref);e['data-word-asset']=ref;e['alt']='Công thức / hình trong hướng dẫn chấm gốc'
   for k in ['width','height']:
    if str(old.get(k,'')).isdigit():e[k]=old[k]
  if e.name in ['td','th']:
   for k in ['rowspan','colspan']:
    if str(old.get(k,'')).isdigit():e[k]=old[k]
 for txt in list(soup.find_all(string=True)):
  txt.replace_with(str(txt).translate(str.maketrans({'\uf044':'Δ','\uf05e':'⊥','\uf0ce':'∈','\uf0ae':'→','\uf0f3':'⇔'})))
 return str(soup),sorted(set(refs))
def tables(root):return [t for t in root.find_all('table') if any(r.find_all(['td','th'],recursive=False) for r in t.find_all('tr') if r.find_parent('table') is t)]
def rows(table):return [r for r in table.find_all('tr') if r.find_parent('table') is table]
def get_keys(root,sid):
 keys={}
 for table in tables(root):
  rr=rows(table)
  for i,row in enumerate(rr[:-1]):
   texts=[plain(c) for c in row.find_all(['td','th'],recursive=False)];vals=[plain(c).strip().upper() for c in rr[i+1].find_all(['td','th'],recursive=False)]
   nums=[]
   for t in texts:
    m=re.fullmatch(r'(?:Câu\s*)?(\d+)',t,re.I);nums.append(int(m[1]) if m else None)
   if len(nums)==len(vals) and sum(n is not None for n in nums)>=4:
    for n,v in zip(nums,vals):
     if n and v in ['A','B','C','D']:keys.setdefault(n,v)
   # Grid with leading 'Câu' and leading 'Đáp án'.
  if sid=='R2-06':
   for row in rr:
    texts=[plain(c) for c in row.find_all(['td','th'],recursive=False)]
    if len(texts)==7 and texts[0].isdigit() and texts[1] in ['A','B','C','D']:keys[int(texts[0])]=texts[1]
 return keys

def solution_groups(root,allowed):
 """Select original table rows by the printed question column, respecting merged cells."""
 groups=defaultdict(list)
 for table in tables(root):
  current=None;active=False;pending=[];spanleft=0
  for row in rows(table):
   cells=row.find_all(['td','th'],recursive=False)
   if not cells:continue
   if spanleft:
    first='';spanleft-=1
   else:
    first=plain(cells[0]);spanleft=int(cells[0].get('rowspan',1))-1
    if not first and len(cells)>1 and re.match(r'^(?:Bài|Câu)',plain(cells[1])):first=plain(cells[1])
   first=first.replace('Bài I ','Bài 1 ')
   # Spaces inside a number are retained only for 1 3 / 1 4, not '13 1,5 điểm'.
   m=re.match(r'^(?:(?:C\s*âu|B\s*ài|Bà\s*i)\s*)?(\d{1,2})(?:\s+(\d)(?=\s*\())?(?=\s|[.:;(]|$)',first,re.I)
   num=int(m[1]+(m[2] or '')) if m else None
   # Only a question column: short, or an explicit Bài/Câu prefix.
   if num in allowed and (len(first)<60 or re.match(r'^(?:Bài|Câu)',first,re.I)):
    current=num;active=True
   if active and current:
    groups[current].append(copy.deepcopy(row))
 return {k:[BeautifulSoup('<table>'+''.join(map(str,v))+'</table>','html.parser')] for k,v in groups.items()}

def paragraph_groups(blocks,allowed):
 out={};starts=[(i,label(plain(x))) for i,x in enumerate(blocks) if label(plain(x))]
 for j,(i,l) in enumerate(starts):
  if l[1] in allowed:out[l[1]]=blocks[i:starts[j+1][0] if j+1<len(starts) else len(blocks)]
 return out

# Word examples with guide numbering different from question numbering.
SOLUTION_NUM={'R1-22':{1:10,2:11,3:12,4:13},'R1-18':{17:18},'R2-10':{3:4,4:5}}
# MC/TF/short item points and exact answers explicitly printed in the corresponding guides.
SPECIAL={
 'R1-18':{9:('true_false',1,None),10:('short_answer',.5,'80'),11:('short_answer',.5,None)},
 'R1-19':{9:('true_false',1,'a) Đúng; b) Sai; c) Đúng; d) Sai'),10:('short_answer',.5,'27'),11:('short_answer',.5,'7')},
 'R1-22':{9:('true_false',1,'a) Đúng; b) Sai; c) Đúng; d) Sai')},
}
# These are source guide block boundaries, so feedback shows only the current question.
GUIDE_RANGES={
 'R1-09':{1:(77,81),2:(81,85),3:(85,90),4:(90,92)},
 'R1-12':{1:(62,65),2:(65,67),3:(67,71),4:(71,73)},
 'R1-18':{9:(59,69),10:(70,71),11:(71,72)},
 'R1-19':{9:(62,68),10:(69,70),11:(70,71)},
 'R1-22':{9:(64,73)},
}

def visible_images(page):
 clips=[fitz.Rect(d['scissor']) for d in page.get_drawings(extended=True) if d['type']=='clip' and fitz.Rect(d['scissor']).get_area()<page.rect.get_area()*.95]
 result=[]
 for info in page.get_image_info():
  raw=fitz.Rect(info['bbox']);inside=[r for r in clips if (r & raw).get_area()>=r.get_area()*.98 and r.get_area()>0]
  box=max(inside,key=lambda r:r.get_area()) if inside else raw & page.rect
  result.append({**info,'bbox':list(box)})
 return result

def pdf_crops(sid,starts,mc,blocks,lastblock):
 doc=fitz.open(D/sid/'source.pdf');lines=json.loads((D/sid/'pdf-lines.json').read_text())
 candidates=[]
 for l in lines:
  txt=l['text'].strip()
  if not re.match(r'^(?:C\s*âu|B\s*ài)',txt) or l['bbox'][0]>=160:continue
  if re.fullmatch(r'(?:Câu|Bài)(?:\s*\d+)?',txt):
   following=sorted([z for z in lines if z['page']==l['page'] and abs(z['bbox'][1]-l['bbox'][1])<2 and l['bbox'][2]-5<=z['bbox'][0]<l['bbox'][2]+15 and z is not l],key=lambda z:z['bbox'][0])
   txt+=''.join(z['text'] for z in following)
  lab=label(txt)
  if lab is None and txt.strip()=='Câu':lab=('Câu',None)
  if lab:candidates.append((l['page'],l['bbox'][1],lab,l))
 candidates.sort(key=lambda x:(x[0],x[1],x[3]['bbox'][0]));chosen=[];cursor=-1
 for _,lab,_ in starts:
  found=next((i for i in range(cursor+1,len(candidates)) if candidates[i][2][1] in [lab[1],None] and candidates[i][2][0].lower()==lab[0].lower()),None)
  if found is None:raise ValueError(f'{sid} PDF cannot locate {lab}, after {cursor}')
  entry=candidates[found];pg,yy,ll,ln=entry
  stemwords=set(re.findall(r'[^\W\d_]{3,}',starts[len(chosen)][2].lower()))
  for z in lines:
   if len(ln['text'].strip())<=12 and z['page']==pg and yy-40<z['bbox'][1]<yy and z['bbox'][0]>=ln['bbox'][2]-6:
    zw=set(re.findall(r'[^\W\d_]{3,}',z['text'].lower()))
    if len(zw&stemwords)>=3:yy=min(yy,z['bbox'][1])
  for info in visible_images(doc[pg]):
   bx=fitz.Rect(info['bbox'])
   if bx.height<=60 and bx.width<=350 and bx.y0<yy<bx.y1 and bx.y1<yy+40:yy=min(yy,bx.y0)
  chosen.append((pg,yy,ll,ln));cursor=found
 # End at printed Hết after last question, before any marking guide or next variant.
 lp,ly,_,_=chosen[-1];ends=[]
 for l in lines:
  if (l['page'],l['bbox'][1])<=(lp,ly+5):continue
  if re.search(r'(?:^|[-–\s])H[Ếế]T(?:$|[-–\s])|HƯỚNG DẪN CHẤM|ĐÁP ÁN|PHÒNG (?:GD|GIÁO)|TRƯỜNG THCS',l['text']):ends.append((l['page'],l['bbox'][1]))
 end=min(ends) if ends else (lp,doc[lp].rect.height-45)
 # Render full-width question sections at 2x. Expand for embedded diagrams crossing a label baseline.
 output=[]
 for qi,(p,y,lab,line) in enumerate(chosen):
  np,ny=(chosen[qi+1][0],chosen[qi+1][1]) if qi+1<len(chosen) else end
  assert (np,ny)>(p,y),(sid,qi,end)
  refs=[];loc=[]
  for pageidx in range(p,np+1):
   page=doc[pageidx];top=max(25,y-2) if pageidx==p else 12;bottom=ny-2 if pageidx==np else page.rect.height-12
   if bottom-top<8:continue
   # Question markers sit next to anchored drawings. Include any image crossing the top edge.
   for im in visible_images(page):
    x0,y0,x1,y1=im['bbox']
    if x1-x0>5 and y1-y0<=60 and y0<top<y1 and y1<=bottom+8:top=max(20,min(top,y0-2))
   clip=fitz.Rect(35,top,page.rect.width-25,bottom)
   dest=R/f'data/assets/{sid}/q{qi+1:02}-p{pageidx+1:02}.png';dest.parent.mkdir(exist_ok=True,parents=True)
   pix=page.get_pixmap(matrix=fitz.Matrix(2,2),clip=clip,alpha=False)
   im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
   # A few published Word copies mark option letters red. Neutralize those letters only.
   for bl in page.get_text('dict',clip=clip)['blocks']:
    for ln in bl.get('lines',[]):
     for sp in ln['spans']:
      if sp['color'] in [0xff0000,0xc00000] and re.fullmatch(r'[ABCD]\.?',sp['text'].strip()):
       bx=fitz.Rect(sp['bbox']) & clip
       rect=(max(0,int((bx.x0-clip.x0)*2)-1),max(0,int((bx.y0-clip.y0)*2)-1),min(im.width,int((bx.x1-clip.x0)*2)+2),min(im.height,int((bx.y1-clip.y0)*2)+2))
       part=im.crop(rect);r,g,b=part.split();gray=ImageChops.darker(ImageChops.darker(r,g),b);im.paste(Image.merge('RGB',(gray,gray,gray)),rect)
   for info in visible_images(page):
    bx=fitz.Rect(info['bbox'])
    if bx.width>65 and bx.height>60 and bx.y0<bottom and bx.y1>top and (bx.y0<top-3 or bx.y1>bottom+3):
     cut=bx & clip
     if not cut.is_empty:ImageDraw.Draw(im).rectangle([(cut.x0-clip.x0)*2,(cut.y0-clip.y0)*2,(cut.x1-clip.x0)*2,(cut.y1-clip.y0)*2],fill='white')
   im.save(dest)
   refs.append(str(dest.relative_to(R)));loc.append({'page':pageidx+1,'bbox':list(clip)})
  # Preserve a full figure when its anchor crosses a question boundary.
  for pageidx in range(p,np+1):
   page=doc[pageidx];top=y if pageidx==p else 12;bottom=ny if pageidx==np else page.rect.height-12
   for fi,info in enumerate(visible_images(page)):
    box=fitz.Rect(info['bbox'])
    if re.search(r'hình|biểu đồ|bảng', ' '.join(plain(z) for z in blocks[starts[qi][0]:starts[qi+1][0] if qi+1<len(starts) else lastblock]),re.I) and box.width>65 and box.height>60 and box.y0<bottom and box.y1>top and (box.y0<top-3 or box.y1>bottom+3):
     dest=R/f'data/assets/{sid}/q{qi+1:02}-figure-{pageidx}-{fi}.png';page.get_pixmap(matrix=fitz.Matrix(2,2),clip=box,alpha=False).save(dest);refs.append(str(dest.relative_to(R)));loc.append({'page':pageidx+1,'bbox':list(box),'role':'complete_figure'})
  output.append((refs,loc))
 if sid=='R1-30':
  dest=R/f'data/assets/{sid}/shared-gdp.png';box=fitz.Rect(35,50,570,333);doc[7].get_pixmap(matrix=fitz.Matrix(2,2),clip=box).save(dest)
  for qi in [12,13]:output[qi][0].insert(0,str(dest.relative_to(R)));output[qi][1].append({'page':8,'bbox':list(box),'role':'shared_context'})
 if sid=='R2-26':
  for indices in [[4,5],[7,8,9]]:
   refs=list(dict.fromkeys(r for qi in indices for r in output[qi][0]));loc=[v for qi in indices for v in output[qi][1]]
   for qi in indices:output[qi]=(refs.copy(),loc.copy())
 return output

def image_class(path):return "word-figure" if "-figure-" in path else "word-question"

def image_markup(path,lab):
 with Image.open(R/path) as im:w,h=im.size
 return f'<img class="{image_class(path)}" data-word-asset="{path}" width="{w}" height="{h}" alt="{lab[0]} {lab[1]} — kết xuất từ Word gốc">'

def build():
 sources={s['id']:s for s in json.loads((D/'staged-sources.json').read_text())};questions=[];exams=[];audit=[];selected=[];errors=[]
 for sid,(a,b,c,d,mc) in SPECS.items():
  blocks=list(blocks_of(BeautifulSoup((D/sid/'html/source.html').read_text(),'html.parser').body))
  starts=[(i,label(plain(blocks[i])),plain(blocks[i])) for i in range(a,b) if label(plain(blocks[i]))]
  keyroot=BeautifulSoup(''.join(map(str,blocks[c:d])),'html.parser');keys=get_keys(keyroot,sid)
  allowed={x[1][1] for x in starts[mc:]};allowed|=set(SOLUTION_NUM.get(sid,{}).values())
  groups=solution_groups(keyroot,allowed);paragraphs=paragraph_groups(blocks[c:d],allowed)
  if sid=='R1-28':
   rr=rows(tables(keyroot)[0]);groups[5]=[BeautifulSoup('<table>'+str(rr[-1])+'</table>','html.parser')]
   groups[4]=[BeautifulSoup('<table>'+''.join(map(str,rr[8:-1]))+'</table>','html.parser')]
  if sid=='R2-29':
   rr=rows(tables(keyroot)[0]);groups[4]=[BeautifulSoup('<table>'+''.join(map(str,rr[17:25]))+'</table>','html.parser')];groups[5]=[BeautifulSoup('<table>'+''.join(map(str,rr[25:32]))+'</table>','html.parser')]
  if sid=='R1-32':
   rr=rows(tables(keyroot)[0]);r=copy.deepcopy(rr[10]);r.find(['td','th'])['rowspan']='1'
   groups[12]=[BeautifulSoup('<table>'+str(r)+'</table>','html.parser')]
   groups[13]=[BeautifulSoup('<table>'+''.join(map(str,rr[11:13]))+'</table>','html.parser')]
  if sid=='R1-09':keys=get_keys(BeautifulSoup(str(blocks[72]),'html.parser'),sid)
  try:crops=pdf_crops(sid,starts,mc,blocks,b)
  except Exception as e:errors.append(str(e));crops=[([],[]) for _ in starts]
  sq=[]
  for i,(bi,lab,t) in enumerate(starts):
   end=starts[i+1][0] if i+1<len(starts) else b;number=lab[1];typ='multiple_choice' if i<mc else 'essay'
   points=(.2 if mc in [15,25] else .25) if i<mc else score(t);answer=keys.get(number) if i<mc else None
   if i>=mc and number in SPECIAL.get(sid,{}):typ,points,answer=SPECIAL[sid][number]
   if sid=='R2-27' and i>=mc and number==4:typ='fill_blank'
   if sid=='R1-14' and i>=mc and number==5:points=.5 # 0.5 explicitly in marking guide
   sn=SOLUTION_NUM.get(sid,{}).get(number,number) if i>=mc else number
   sol=[]
   if i>=mc:
    if number in GUIDE_RANGES.get(sid,{}):lo,hi=GUIDE_RANGES[sid][number];sol=blocks[lo:hi]
    else:sol=groups.get(sn) or paragraphs.get(sn) or []
   sh,sa=sanitize(sol,sid) if sol else ('',[])
   if i>=mc and not sol:errors.append(f'{sid} {lab}: missing individual guide')
   if i<mc and not answer:errors.append(f'{sid} MC{number}: missing key')
   if points is None:errors.append(f'{sid} {lab}: missing score')
   refs,loc=crops[i];text='\n'.join(plain(x) for x in blocks[bi:end]);qid=f'{sid}-Q{i+1:02}'
   q={'id':qid,'exam_id':sid,'source_id':sid,'term':int(sid[1]),'original_label':f'{lab[0]} {number}','type':typ,'content':text,'content_format':'word_render','content_html':''.join(image_markup(r,lab) for r in refs),'inline_assets':refs,'source_locator':{'word_blocks':[bi,end],'rendered_pdf':loc},'source_pages':sorted(set(x['page'] for x in loc)),'assets':[],'tables':[],'options':[{'id':k,'content':f'Phương án {k} trong đề gốc'} for k in 'ABCD'] if typ=='multiple_choice' else [],'answer':{'text':answer,'value':answer,'provenance':'source_marking_guide'} if answer else None,'score':points,'score_provenance':'printed_question_or_marking_guide','topic':None,'level':None,'explanation':{'summary':'','images':[],'content_html':sh,'inline_assets':sa,'source_word_blocks':[c,d]},'auto_gradable':bool(typ=='multiple_choice' and answer),'review':{'status':'source_matched','issues':[]},'grading_method':'exact_source_key' if typ=='multiple_choice' else 'teacher_rubric'}
   if i>=mc and not q['answer']:q['answer']={'text':'Xem lời giải và thang điểm của câu này trong hướng dẫn chấm.','value':None,'provenance':'source_marking_guide'}
   if sid=='R1-28' and i in [1,2]:
    # These Word text frames overlap vertically in PDF; native Word runs preserve the exact question boundary.
    nh,na=sanitize(blocks[bi:end],sid);q['content_html']=nh;q['inline_assets']=na;q['rendering_mode']='native_word_html'
   shared={'R1-11':{11:(26,28),12:(26,28)},'R2-02':{11:(22,25),12:(22,25)},'R2-07':{6:(13,14),7:(13,14)}}
   if i<mc and number in shared.get(sid,{}):
    lo,hi=shared[sid][number];ch,ca=sanitize(blocks[lo:hi],sid);q['shared_context_html']=ch;q['inline_assets']+=ca;q['source_locator']['shared_word_blocks']=[lo,hi]
   if '\uf098' in sh:q['review']['issues'].append('LEGACY_GLYPH_IN_SOURCE_GUIDE');q['review']['status']='teacher_check_required'
   if sid in ['R1-18','R1-28','R1-32','R2-10','R2-29'] and i>=mc:q['review']['issues'].append('SOURCE_GUIDE_LABEL_LAYOUT_CHECKED')
   sq.append(q)
  total=sum(q['score'] or 0 for q in sq)
  if abs(total-10)>1e-8:errors.append(f'{sid}: total {total}')
  s=copy.deepcopy(sources[sid]);s.pop('error',None);s['provenance_type']='republication';s['publisher']='THCS.ToanMath.com';s['issuing_body_evidence']=' '.join(plain(x) for x in blocks[:min(a,3)]);s['official_status']='institution_named_in_document; independent_primary_publication_not_verified';selected.append(s)
  exams.append({'id':sid,'source_id':sid,'term':int(sid[1]),'title':s['title'],'question_ids':[q['id'] for q in sq],'duration_minutes':90,'total_score':total,'source_url':s['article_url'],'word_file':s['file'],'source_type':'word_exam_with_marking_guide','variant':'one_selected_complete_variant','validation':{'score_sum':total,'key_count':len(keys)}})
  questions.extend(sq);audit.append({'id':sid,'questions':len(sq),'mc':mc,'keys':len(keys),'points':total,'guides':sum(bool(q['explanation']['content_html']) for q in sq)})
  print(sid,len(sq),'questions',len(keys),'keys',total,'points',flush=True)
 bank={'schema_version':'2.0','version':'math8-reviewed40-v2','subject':'Toán','grade':8,'sources':selected,'exams':exams,'questions':questions,'notes':['40 Word exam/guide pairs, 20 per semester. Publisher is a secondary source; original files and provenance retained.','Exact MC grading follows the printed key. Essay assessment requires the source rubric and teacher judgement.']}
 (D/'draft-bank.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2));(D/'import-audit.json').write_text(json.dumps({'exams':audit,'errors':errors,'excluded':EXCLUDED},ensure_ascii=False,indent=2));print('ERRORS',json.dumps(errors,ensure_ascii=False,indent=2));print('TOTAL',len(questions))
if __name__=='__main__':build()
