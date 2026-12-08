"""Source integrity, exam completeness, grading and offline browser regressions."""
import json,hashlib,zipfile,collections,re
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright,expect
R=Path(__file__).resolve().parents[1];B=json.loads((R/'data/question-bank.json').read_text());assert B['version']=='math8-reviewed40-v2'
assert len(B['sources'])==len(B['exams'])==40
assert collections.Counter(e['term'] for e in B['exams'])=={1:20,2:20}
assert len({s['sha256'] for s in B['sources']})==40
for s in B['sources']:
 p=R/s['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==s['sha256']
 if s['format']=='docx':
  with zipfile.ZipFile(p) as z:assert 'word/document.xml' in z.namelist()
 else:assert p.read_bytes().startswith(bytes.fromhex('d0cf11e0a1b11ae1'))
Q={q['id']:q for q in B['questions']};assert len(Q)==len(B['questions'])
for e in B['exams']:
 qs=[Q[k] for k in e['question_ids']];assert abs(sum(q['score'] for q in qs)-10)<1e-8
 assert all(q['source_id']==e['source_id'] and q['term']==e['term'] for q in qs)
for q in Q.values():
 assert q['content_html'] and q['source_locator']['rendered_pdf']
 refs=q['inline_assets']+q['explanation']['inline_assets'];assert all((R/p).is_file() for p in refs)
 for html in [q['content_html'],q.get('shared_context_html',''),q['explanation']['content_html']]:
  soup=BeautifulSoup(html,'html.parser');assert not soup.select('script,iframe,object');assert all(x.get('data-word-asset') in refs for x in soup.select('img'))
 if q['type']=='multiple_choice':assert q['auto_gradable'] and q['answer']['value'] in 'ABCD'
 else:assert not q['auto_gradable'] and q['explanation']['content_html']
assert not json.loads((R/'data/rebuild-40/import-audit.json').read_text())['errors']
with sync_playwright() as p:
 browser=p.chromium.launch();ctx=browser.new_context(offline=True,viewport={'width':1440,'height':1000});page=ctx.new_page();errors=[];network=[]
 page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:network.append(r.url) if r.url.startswith('http') else None)
 page.goto((R/'index.html').as_uri(),timeout=180000);expect(page.locator('#exam-count')).to_have_text('20 đề / mã đề');page.locator('#term-2').click();expect(page.locator('#exam-count')).to_have_text('20 đề / mã đề')
 page.locator('#student').fill('Kiểm thử ngân hàng mới');page.locator('#mode-exam').click();page.locator('#start').click();page.locator('#dialog-ok').click();assert page.locator('#check').count()==0;assert not page.locator('.rubric').count()
 page.wait_for_function("[...document.querySelectorAll('.word-render img')].every(i=>i.complete&&i.naturalWidth>0)");first=page.evaluate('Q.get(session.ids[0]).answer.value');page.locator(f'input[value="{first}"]').check();deadline=page.evaluate('session.deadline');page.reload(timeout=180000);page.locator('#resume').click();expect(page.locator(f'input[value="{first}"]')).to_be_checked();assert page.evaluate('session.deadline')==deadline
 page.locator('#flag').click();expect(page.locator('#flag')).to_have_attribute('aria-pressed','true')
 page.locator('#submit').click();page.locator('#dialog-ok').click();assert page.evaluate('gradeSummary().score')==.25;assert page.evaluate('gradeSummary().pending')==7
 page.locator('[data-review]').last.click();expect(page.locator('.rubric')).to_be_visible()
 # Every exact source key must award exactly its printed points; wrong/unanswered must award zero.
 assert page.evaluate("BANK.questions.filter(q=>q.auto_gradable).every(q=>automaticGrade(q,q.answer.value).score===q.score&&automaticGrade(q,'?').score===0)")
 assert page.evaluate("BANK.questions.filter(q=>!q.auto_gradable).every(q=>automaticGrade(q,'anything')===null)")
 page.locator('#result-home').click();page.locator('#mode-practice').click();page.locator('#start').click();page.locator('#dialog-ok').click();page.locator('input[value="A"]').check();page.locator('#check').click();expect(page.locator('#feedback')).to_contain_text('đáp án nguồn')
 # All questions and individual guides render and resolve embedded assets.
 count=page.evaluate('''()=>{let n=0;for(const e of BANK.exams){session.examId=e.id;session.ids=[...e.question_ids];session.answers={};session.flags={};session.current=0;session.status='active';session.deadline=Date.now()+600000;renderWork();for(let i=0;i<session.ids.length;i++){session.current=i;renderQuestion();const q=Q.get(session.ids[i]);if(!document.querySelector('.word-render img'))throw Error(q.id);for(const img of document.querySelectorAll('[data-word-asset]'))if(!img.src.startsWith('data:'))throw Error(q.id);if(!q.auto_gradable){session.answers[q.id]='Bài làm';renderFeedback(q);for(const img of document.querySelectorAll('#feedback img'))if(!img.src.startsWith('data:'))throw Error('guide '+q.id)}n++}}return n}''');assert count==len(Q)
 # Countdown expiry uses the same submission path and locks input.
 page.evaluate("session.deadline=Date.now()-1;tick()");assert page.evaluate('session.status')=='submitted';expect(page.locator('#download-result')).to_be_visible()
 page.locator('#result-home').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.screenshot(path=str(R/'deliverables/rebuild40-mobile.png'),full_page=True)
 page.set_viewport_size({'width':1440,'height':1000});page.screenshot(path=str(R/'deliverables/rebuild40-library.png'),full_page=True)
 decoded=page.evaluate('''async()=>{const entries=Object.values(ASSETS);let n=0;async function worker(){while(n<entries.length){const i=n++;const img=new Image();img.src=entries[i];await img.decode();if(!img.naturalWidth)throw Error('invalid image '+i)}}await Promise.all(Array.from({length:8},worker));return entries.length}''');assert decoded>1000
 assert not errors,errors;assert not network,network;browser.close()
report={'status':'passed','sources':40,'term1_exams':20,'term2_exams':20,'questions':len(Q),'auto_graded_mc':sum(q['auto_gradable'] for q in Q.values()),'checks':['Word signatures and SHA256','40 complete 10-point papers','Question-specific marking guides','Exact MC correct/wrong/blank scoring; essays never auto-scored','Offline rendering of all questions and guides','Save/reload preserves answers and deadline','Practice feedback, exam submission, expiry auto-submission','Mobile layout without horizontal overflow']}
(R/'deliverables/rebuild40-tests.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2))
