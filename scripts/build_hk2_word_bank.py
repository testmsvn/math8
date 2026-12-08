"""Import one reviewed exam block per actual Word source; preserve equation previews and tables."""
import copy,hashlib,json,re,html
from pathlib import Path
from bs4 import BeautifulSoup,NavigableString
from PIL import Image
from convert_hk2_word import blocks_of
R=Path(__file__).resolve().parents[1]
# Half-open converted-Word block ranges, inspected against the source headings.
# One complete main variant from each file: never mix answers from a second variant.
RANGES={1:(4,64,0,0),2:(10,73,105,130),3:(1,41,43,59),4:(4,65,67,85),5:(9,56,56,66),6:(2,70,106,128),7:(17,80,84,125),8:(1,20,23,34),9:(14,64,76,85),10:(1,19,22,28),11:(1,43,49,58),12:(12,71,76,119),13:(9,30,55,61),14:(16,33,46,48),15:(12,65,66,77),16:(1,38,46,72),17:(1,55,56,98),18:(3,50,53,70),19:(25,79,139,148),20:(1,47,57,64),21:(1,57,58,70),22:(1,49,65,75),23:(1,35,40,49),24:(1,48,50,61),25:(5,53,73,86),26:(2,47,55,67),27:(5,76,79,90),28:(3,75,94,112),29:(1,44,47,60),30:(1,42,92,105)}
MC={1:12,2:12,3:8,4:12,5:12,6:12,7:12,8:0,9:12,10:0,11:8,12:12,13:0,14:0,15:12,16:8,17:12,18:12,19:12,20:12,21:15,22:12,23:8,24:12,25:12,26:12,27:25,28:25,29:12,30:8}
ALLOWED={'p','div','span','strong','b','i','em','u','sub','sup','br','table','thead','tbody','tfoot','tr','td','th','ul','ol','li','img','h1','h2','h3','h4'}
SYMBOLS=str.maketrans({'\uf044':'Δ','\uf072':'△','\uf0ce':'∈','\uf0b9':'≠','\uf0de':'⇒','\uf0ae':'→','\uf022':'∀'})
def plain(el):return re.sub(r'\s+',' ',el.get_text('',strip=False)).strip().translate(SYMBOLS)
def unfloat(el):
 el=copy.deepcopy(el)
 # Text frames are anchored mid-word in Word; put their contents after the owning paragraph.
 frames=[x for x in el.select('[id^="Frame"],.sd-abs-pos') if not x.find_parent(attrs={'id':re.compile('^Frame')})]
 for x in frames:x.extract();el.append(x)
 return el

def sanitize(nodes,sid):
 soup=BeautifulSoup(''.join(str(unfloat(el)) for el in nodes),'html.parser');folder=R/'data/hk2-word'/sid/'html';refs=[]
 for comment in soup.find_all(string=lambda t:isinstance(t,__import__('bs4').Comment)):comment.extract()
 for el in list(soup.find_all(True)):
  if el.name in ['script','style','iframe','object','embed','link','meta']:el.decompose();continue
  if el.name not in ALLOWED:el.unwrap();continue
  old=dict(el.attrs);el.attrs={}
  if el.name=='img':
   name=old.get('src','');p=(folder/name).resolve();assert p.is_relative_to(folder.resolve()) and p.is_file(),p
   with Image.open(p) as im:w,h=im.size
   dest=R/'data/assets'/sid/(p.stem+'.png');dest.parent.mkdir(exist_ok=True,parents=True)
   if not dest.exists():
    with Image.open(p) as im:im.convert('RGBA').save(dest)
   ref=str(dest.relative_to(R));refs.append(ref);el['data-word-asset']=ref;el['alt']='Công thức hoặc hình từ bản Word';el['width']=str(min(int(old.get('width',w)),900));el['height']=str(int(old.get('height',h)))
  elif el.name in ['td','th']:
   for attr in ['rowspan','colspan']:
    if str(old.get(attr,'')).isdigit():el[attr]=old[attr]
  elif el.name=='ol':
   if str(old.get('start','')).isdigit():el['start']=old['start']
 for txt in list(soup.find_all(string=True)):
  if isinstance(txt,NavigableString):txt.replace_with(re.sub(r'\s+',' ',str(txt)).translate(SYMBOLS))
 # Remove empty layout spacers / blank answer sheets, retaining any actual diagrams.
 for el in reversed(soup.find_all(['p','span','table'])):
  if not el.get_text(strip=True) and not el.find('img'):el.decompose()
 return str(soup),sorted(set(refs))

def get_keys(nodes,sid):
 keys={};root=BeautifulSoup(''.join(map(str,nodes)),'html.parser')
 for table in root.find_all('table'):
  rows=[tr.find_all(['td','th'],recursive=False) for tr in table.find_all('tr')]
  for i,row in enumerate(rows[:-1]):
   texts=[plain(c) for c in row]
   if len(texts)<5 or not re.search('Câu',texts[0],re.I):continue
   nums=[re.sub(r'\D','',t) for t in texts[1:]];values=[plain(c) for c in rows[i+1][1:]]
   if len(nums)==len(values) and all(nums) and all(v in ['A','B','C','D'] for v in values):keys.update(zip(nums,values))
 # This answer table contains six codes; select only the explicitly printed code 801.
 if sid=='W2-28':
  for row in root.select('tr'):
   cells=[plain(c) for c in row.find_all(['td','th'],recursive=False)]
   if len(cells)==7 and cells[0].isdigit() and cells[1] in 'ABCD':keys[cells[0]]=cells[1]
 return keys

def extract_options(markup):
 soup=BeautifulSoup(markup,'html.parser');found={}
 # Single option cells/paragraphs carry the original mathematical images with them.
 for el in soup.find_all(['td','p']):
  t=plain(el);m=re.match(r'^([ABCD])\s*[.)]\s*',t)
  if m and len(re.findall(r'(?:^|\s)[ABCD]\s*[.)]',t))==1:found.setdefault(m[1],{'id':m[1],'content':t,'content_html':str(el)})
 if set(found)==set('ABCD'):return [found[k] for k in 'ABCD']
 # Keep combined-layout choices in the question HTML rather than guessing their boundaries.
 return []

def topic(text):
 for words,name in [(('xác suất','ngẫu nhiên','biến cố'),'Xác suất'),(('biểu đồ','thống kê'),'Thống kê'),(('hình chóp',),'Hình chóp đều'),(('tam giác','đồng dạng'),'Tam giác đồng dạng'),(('hàm số','đường thẳng','đồ thị'),'Hàm số và đồ thị'),(('phương trình','vận tốc'),'Phương trình và bài toán thực tế'),(('phân thức','biểu thức'),'Phân thức đại số')]:
  if any(x in text.lower() for x in words):return name
 return None
sources=json.loads((R/'data/hk2-word/sources.json').read_text());questions=[];exams=[];audit=[]
for s in sources:
 sid=s['id'];n=int(sid[-2:]);a,b,ka,kb=RANGES[n]
 soup=BeautifulSoup((R/f'data/hk2-word/{sid}/html/source.html').read_text(),'html.parser');blocks=list(blocks_of(soup.body))
 if n==10:
  raw=str(blocks[6]);cut=re.search(r'<b>Bài\s+2',raw).start()
  blocks[6:7]=[BeautifulSoup(raw[:cut]+'</p>','html.parser'),BeautifulSoup('<p>'+raw[cut:],'html.parser')]
 nodes=blocks[a:b];keynodes=blocks[ka:kb] if kb else [];keys=get_keys(keynodes,sid)
 solution_html,solution_images=sanitize(keynodes,sid);keytext='\n'.join(plain(x) for x in keynodes)
 starts=[];section='multiple_choice' if MC[n] else 'essay';seen_bai=False
 for i in range(a,b):
  t=plain(unfloat(blocks[i]));t=re.sub(r'C\s+âu','Câu',t)
  if re.search(r'^(?:[ABIVX]+\.|Phần|PHẦN|II\.|III\.|IV\.).*(?:TỰ LUẬN|Tự luận|tự luận)',t):section='essay'
  elif re.search(r'^(?:Phần|PHẦN|II\.|III\.).*(?:đúng.sai|Đúng.{0,5}Sai|đúng sai)',t,re.I):section='true_false'
  elif re.search(r'^(?:Phần|PHẦN|III\.).*(?:trả lời ngắn)',t,re.I):section='short_answer'
  m=re.match(r'^(Câu|Bài|Bai)\s*([0-9][0-9\s]*|[IVX]+)\s*([.:()]|\s)',t)
  if not m:continue
  if m[1]=='Câu' and seen_bai and n==2:continue # nested Câu 1),2) inside Bài 3
  if m[1] in ['Bài','Bai']:seen_bai=True;section='essay'
  number=re.sub(r'\s+','',m[2]);typ=section
  if len(starts)<MC[n]:typ='multiple_choice'
  if n==6 and i>=60:typ='essay'
  starts.append((i,m[1]+' '+number,typ))
 eid=sid+'-E1';qs=[]
 for ix,(start,label,typ) in enumerate(starts):
  end=starts[ix+1][0] if ix+1<len(starts) else b
  selected=[]
  for i in range(start,end):
   t=plain(blocks[i])
   if i>start and re.match(r'^(?:[ABIVX]+\.\s*(?:PHẦN\s*)?(?:TỰ LUẬN|TRẮC NGHIỆM)|(?:Phần|PHẦN)\s*[123IVX]+[.:])',t):break
   selected.append(blocks[i])
  markup,images=sanitize(selected,sid);text='\n'.join(plain(x) for x in selected)
  options=extract_options(markup) if typ=='multiple_choice' else []
  if typ=='short_answer' and re.search(r'điền|…{2,}',text,re.I):typ='fill_blank'
  if n==12 and label in ['Câu 13','Câu 14','Câu 15','Câu 16']:typ='true_false'
  if n==2 and label=='Câu 13':typ='true_false'
  if n==2 and label in ['Câu 14','Câu 15']:typ='short_answer'
  if n==4 and label in ['Câu 13','Câu 14']:typ='true_false'
  if n==4 and label in ['Câu 15','Câu 16','Câu 17']:typ='short_answer'
  # Source explicitly has single true/false statements in this paper, not four subparts.
  response_parts=['statement'] if n==12 and typ=='true_false' else ['a','b','c','d'] if typ=='true_false' else []
  scorematch=re.search(r'\(\s*(\d+(?:[,.]\d+)?)\s*(?:điểm|đ)\s*\)',text[:110],re.I)
  score=float(scorematch[1].replace(',','.')) if scorematch else None
  key=keys.get(label.split()[-1]) if typ=='multiple_choice' else None
  issues=['WORD_LAYOUT_REVIEW_REQUIRED','ASSESSMENT_LEVEL_NOT_MAPPED']
  if not key:issues.append('ANSWER_NOT_ALIGNED' if keynodes else 'ANSWER_KEY_NOT_IN_WORD')
  if score is None:issues.append('SCORE_NOT_ALIGNED')
  if typ=='multiple_choice' and not options:issues.append('OPTIONS_DISPLAYED_IN_WORD_CONTENT')
  if n==4:issues.append('SOURCE_SECTION_NUMBERING_MISMATCH')
  if any(0xe000<=ord(c)<=0xf8ff for c in markup):issues.append('LEGACY_SYMBOL_FONT_REVIEW_REQUIRED')
  q=dict(id=f'{eid}-Q{ix+1:03}',exam_id=eid,source_id=sid,term=2,original_label=label,type=typ,topic=topic(text),assessment_level=None,content=text,content_html=markup,content_format='word_html',options=options,answer={'kind':'source_key','text':key} if key else None,score=score,explanation={'summary':None,'verbatim_ocr':None,'text':keytext,'content_html':solution_html,'inline_assets':solution_images,'pages':[],'images':[],'scope':'exam_answer_section_not_question_aligned'},source_pages=[],source_locator={'kind':'word_html_blocks','start':start,'end_exclusive':end,'file':s['file']},assets=[],inline_assets=images,tables=[],subquestions=[],response_parts=response_parts,review={'status':'needs_review','content_check':'word_extracted_with_equation_images','answer_check':'key_candidate' if key else 'unresolved','issues':issues},auto_gradable=False)
  q['content_sha256']=hashlib.sha256(markup.encode()).hexdigest();qs.append(q);questions.append(q)
 exams.append({'id':eid,'source_id':sid,'term':2,'title':s['title'],'question_ids':[q['id'] for q in qs],'source_format':'docx','selected_variant':'First complete exam variant in the source; original code retained in source heading','source_heading_html':sanitize(blocks[a:min(a+3,b)],sid)[0] if not starts or starts[0][0]>a+2 else None,'question_pages':[],'answer_pages':[],'expected_total_score':10,'known_total_score':sum(q['score'] or 0 for q in qs),'score_check':'incomplete' if any(q['score'] is None for q in qs) else 'passed' if sum(q['score'] for q in qs)==10 else 'mismatch'})
 exams[-1]['explanation']=qs[0]['explanation']
 for q in qs:q['explanation']={'summary':None,'verbatim_ocr':None,'pages':[],'images':[],'reference':eid,'scope':'exam_answer_section_not_question_aligned'}
 audit.append({'source':sid,'questions':len(qs),'labels':[q['original_label'] for q in qs],'types':[q['type'] for q in qs],'word_images':len(set(p for q in qs for p in q['inline_assets'])),'key_candidates':len(keys),'word_range':[a,b],'answer_range':[ka,kb]})
 print(sid,len(qs),' | '.join(q['original_label'] for q in qs),flush=True)
assert len(exams)==30 and all(e['question_ids'] for e in exams)
bank={'schema_version':'1.0.0','language':'vi','subject':'Toán','grade':8,'term':2,'status':'teacher_review_required','sources':sources,'exams':exams,'questions':questions}
(R/'data/hk2-word/question-bank.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2));(R/'data/hk2-word/import-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
hk1=json.loads((R/'data/hk1/question-bank.json').read_text())
for group in ['sources','exams','questions']:
 for item in hk1[group]:item['term']=1
merged={**hk1,'term':None,'terms':[1,2]}
for group in ['sources','exams','questions']:merged[group]=hk1[group]+bank[group]
(R/'data/question-bank.json').write_text(json.dumps(merged,ensure_ascii=False,indent=2))
print('TOTAL:',len(questions),'HK2 questions,',len(merged['questions']),'combined')
