import json,hashlib,zipfile,re
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright,expect
R=Path(__file__).resolve().parents[1];b=json.loads((R/'data/question-bank.json').read_text());w=json.loads((R/'data/hk2-word/question-bank.json').read_text())
assert len(w['sources'])==30 and len(w['exams'])==30
for s in w['sources']:
 f=R/s['file'];assert f.suffix=='.docx';assert hashlib.sha256(f.read_bytes()).hexdigest()==s['sha256']
 with zipfile.ZipFile(f) as z:assert 'word/document.xml' in z.namelist()
assert len({s['sha256'] for s in w['sources']})==30
old=json.loads((R/'data/hk1/question-bank.json').read_text())
for q in old['questions']:
 new=next(x for x in b['questions'] if x['id']==q['id']);assert {k:v for k,v in new.items() if k!='term'}==q
for q in w['questions']:
 assert q['content_format']=='word_html' and q['content_html']
 soup=BeautifulSoup(q['content_html'],'html.parser')
 assert not soup.select('script,iframe,object')
 for img in soup.select('img'):assert img.get('data-word-asset') in q['inline_assets'];assert (R/img['data-word-asset']).is_file()
 assert not q['auto_gradable']
keys={q['id'] for q in b['questions']};assert len(keys)==len(b['questions'])
results=[]
with sync_playwright() as p:
 browser=p.chromium.launch();context=browser.new_context(offline=True,viewport={'width':1440,'height':1000});page=context.new_page();errors=[];network=[]
 page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:network.append(r.url) if r.url.startswith('http') else None)
 page.goto((R/'index.html').as_uri(),timeout=120000)
 expect(page.locator('#exam-count')).to_have_text('28 đề / mã đề');page.locator('#term-2').click();expect(page.locator('#exam-count')).to_have_text('30 đề / mã đề');assert page.locator('[data-exam]').first.get_attribute('data-exam').startswith('W2-')
 page.locator('#student').fill('Học sinh Kì 2');page.screenshot(path=str(R/'deliverables/hk2-library.png'),full_page=True)
 page.locator('#mode-exam').click();page.locator('#start').click();page.locator('#dialog-ok').click();expect(page.locator('.word-content')).to_be_visible();assert page.locator('#check').count()==0
 page.locator('input[value="A"]').check();expect(page.locator('#progress-copy')).to_have_text('1 / 21');page.locator('#flag').click();deadline=page.evaluate('session.deadline');page.reload();expect(page.locator('#term-2')).to_have_attribute('aria-pressed','true');page.locator('#resume').click();expect(page.locator('input[value="A"]')).to_be_checked();assert page.evaluate('session.deadline')==deadline
 images=page.locator('.word-content img');images.first.scroll_into_view_if_needed();page.wait_for_function("[...document.querySelectorAll('.word-content img')].filter(i=>i.getBoundingClientRect().top<innerHeight).every(i=>i.complete&&i.naturalWidth>0)")
 page.screenshot(path=str(R/'deliverables/hk2-question.png'),full_page=True)
 page.locator('#submit').click();page.locator('#dialog-ok').click();page.locator('[data-review]').first.click();expect(page.locator('.review-content .word-content').first).to_be_visible()
 results.append('Kì 2: 30 đề Word, chọn đáp án, lưu/khôi phục, giữ đồng hồ, nộp và xem lại')
 # Ensure one-statement true/false papers do not force four invented answers.
 page.locator('#result-home').click();page.locator('#search').fill('Nguyễn Huệ');page.locator('[data-exam="W2-12-E1"]').click();page.locator('#mode-practice').click();page.locator('#start').click();page.locator('#dialog-ok').click();page.locator('[data-pos="12"]').click();assert page.locator('.tf-row').count()==1;page.locator('[data-part="statement"][value="false"]').check();expect(page.locator('#progress-copy')).to_have_text('1 / 22');page.locator('#check').click();expect(page.locator('#feedback')).to_contain_text('Phản hồi')
 page.locator('#submit').click();page.locator('#dialog-ok').click();page.locator('[data-review]').first.click();page.locator('.review-content details').filter(has=page.locator('summary',has_text='Hướng dẫn chấm từ Word')).first.locator('summary').click();assert page.locator('.review-content [data-word-asset]').count()>0
 results.append('Đúng/sai một nhận định và công thức trong phần lời giải Word')
 # Render all imported questions and check no wrong semester bleeds into selection.
 count=page.evaluate('''()=>{let n=0;for(const e of BANK.exams.filter(e=>e.term===2)){session.examId=e.id;session.ids=[...e.question_ids];session.answers={};session.flags={};session.current=0;session.status='active';session.deadline=Date.now()+600000;renderWork();for(let i=0;i<e.question_ids.length;i++){session.current=i;renderQuestion();for(const img of document.querySelectorAll('[data-word-asset]')){if(!img.src.startsWith('data:'))throw Error(img.dataset.wordAsset)}n++}}return n}''')
 assert count==len(w['questions'])
 page.set_viewport_size({'width':390,'height':844});page.evaluate("session.examId='W2-02-E1';session.ids=[...E.get(session.examId).question_ids];session.current=0;renderWork()");assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(R/'deliverables/hk2-mobile.png'),full_page=True)
 results.append(f'{count} câu Word render đủ ảnh; điện thoại không tràn ngang')
 # A legacy HK1 save must remain resumable with unchanged answers.
 page.evaluate("session.examId='ORIGINAL-E1';session.ids=[...E.get(session.examId).question_ids];session.current=0;session.answers={[session.ids[0]]:'Bài Kì 1 cũ'};session.flags={};persist()")
 page.reload();expect(page.locator('#term-1')).to_have_attribute('aria-pressed','true');page.locator('#resume').click();expect(page.locator('#response')).to_have_value('Bài Kì 1 cũ');results.append('Bảo toàn 372 câu Kì 1 và phiên làm bài đã lưu')
 assert not errors,errors;assert not network,network;browser.close()
report={'status':'passed','word_sources':30,'term2_exams':30,'term2_questions':len(w['questions']),'combined_exams':len(b['exams']),'combined_questions':len(b['questions']),'checks':results}
(R/'deliverables/hk2-word-tests.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2))
