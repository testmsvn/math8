"""Real browser checks against the standalone file with networking disabled."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
R=Path(__file__).resolve().parents[1];URL=(R/'index.html').as_uri();results=[]
with sync_playwright() as p:
 browser=p.chromium.launch()
 context=browser.new_context(viewport={'width':1440,'height':1000},offline=True,accept_downloads=True)
 page=context.new_page();errors=[];network=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.goto(URL);expect(page.locator('#exam-count')).to_have_text('28 đề / mã đề')
 assert page.evaluate('BANK.questions.filter(q=>(q.term||1)===1).length')==372
 assert page.evaluate('BANK.questions.every(q=>q.assets.every(a=>ASSETS[a.path]) && q.explanation.images.every(p=>ASSETS[p]))')
 page.screenshot(path=str(R/'deliverables/website-desktop.png'),full_page=True)
 page.locator('#start').click();expect(page.locator('#student-error')).to_be_visible()
 page.locator('#student').fill('Học sinh thử nghiệm');page.locator('#mode-exam').click();page.locator('#start').click();expect(page.locator('#modal')).to_be_visible();page.locator('#dialog-cancel').click();expect(page.locator('#exam-grid')).to_be_visible()
 page.locator('#start').click();page.locator('#dialog-ok').click();expect(page.locator('#clock')).to_have_text('90:00');assert page.locator('.katex').count()>0
 assert page.locator('#check').count()==0
 assert page.locator('#question-panel').get_by_text('Đáp án tham khảo').count()==0
 page.locator('#response').fill('1) A = 18\n2) B = -6x^2 + 12x - 7');page.locator('#flag').click();expect(page.locator('#progress-copy')).to_have_text('1 / 5');page.locator('#next').click();expect(page.locator('#qheading')).to_contain_text('Câu / bài 2')
 deadline=page.evaluate('session.deadline');page.reload();page.locator('#resume').click();assert page.evaluate('session.deadline')==deadline;page.locator('[data-pos="0"]').click();expect(page.locator('#response')).to_contain_text('A = 18');expect(page.locator('#flag')).to_have_attribute('aria-pressed','true')
 page.locator('#submit').click();expect(page.locator('#dialog-copy')).to_contain_text('4 câu chưa trả lời');page.locator('#dialog-cancel').click();expect(page.locator('#response')).to_be_editable();page.locator('#submit').click();page.locator('#dialog-ok').click();expect(page.locator('.result-hero')).to_be_visible();assert page.evaluate('session.status')=='submitted';assert page.locator('#response').count()==0
 page.locator('[data-review]').first.click();expect(page.locator('.answer-feedback').first).to_contain_text('18')
 with page.expect_download() as info:page.locator('#download-result').click()
 download=info.value;payload=json.load(open(download.path()));assert payload['student']=='Học sinh thử nghiệm';assert payload['score'] is None;assert payload['responses'][0]['answer'].startswith('1) A');assert 'explanation' not in payload;assert not any('correct' in r for r in payload['responses'])
 results.append('Thi thử: nhập tên, bắt đầu/hủy, LaTeX, lưu bài, đánh dấu, chuyển câu, khôi phục đồng hồ, xác nhận nộp, khóa bài, xuất JSON')
 # Practice feedback, MC selection and all question formats.
 page.locator('#result-home').click();page.locator('#mode-practice').click();page.locator('#search').fill('Hát Môn');page.locator('[data-exam="NET01-V1"]').click();page.locator('#start').click();page.locator('#dialog-ok').click();page.locator('#check').click();expect(page.locator('#toast')).to_contain_text('trả lời đầy đủ');assert page.locator('#feedback').inner_text()==''
 page.locator('input[name="response"][value="A"]').check();page.locator('#check').click();expect(page.locator('#feedback')).to_contain_text('Đáp án tham khảo');page.locator('input[name="response"][value="B"]').check();assert page.locator('#feedback').inner_text()==''
 page.locator('[data-pos="12"]').click();assert page.locator('.tf-row').count()==4
 for k in ['a','b','c']:page.locator(f'[data-part="{k}"][value="true"]').check()
 assert not page.evaluate('answered(Q.get(session.ids[12]),session.answers[session.ids[12]])')
 page.locator('[data-part="d"][value="false"]').check();assert page.evaluate('answered(Q.get(session.ids[12]),session.answers[session.ids[12]])')
 page.locator('[data-pos="13"]').click();page.locator('#response').fill('a) 24x; b) xem bài giải');assert page.evaluate('session.answers[session.ids[13]].includes("24x")')
 page.locator('[data-pos="0"]').click();expect(page.locator('input[name="response"][value="B"]')).to_be_checked()
 # Source image load and lightbox while offline.
 page.locator('.image-open').first.click();expect(page.locator('#modal')).to_be_visible();assert page.locator('#dialog-copy img').evaluate('(img)=>img.complete && img.naturalWidth>0');page.locator('#dialog-cancel').click()
 results.append('Ôn luyện: phản hồi từng câu, sửa đáp án, trắc nghiệm, đúng/sai đủ 4 ý, trả lời ngắn, ảnh gốc/phóng to ngoại tuyến')
 # Deadline also works while a confirmation dialog is open.
 page.locator('#submit').click();page.evaluate('session.deadline=Date.now()+500;persist()');expect(page.locator('.result-hero')).to_be_visible(timeout=5000);assert page.evaluate('session.submitReason')=='timeout';expect(page.locator('#modal')).not_to_be_visible()
 results.append('Hết giờ: tự nộp và đóng hộp xác nhận, giữ nguyên câu trả lời')
 # Expired saved work submits immediately on reload, rather than resetting duration.
 page.evaluate("const saved=structuredClone(session);saved.status='active';saved.submittedAt=null;saved.startedAt=Date.now()-120000;saved.deadline=Date.now()-1000;localStorage.setItem(KEY,JSON.stringify(saved))")
 page.reload();expect(page.locator('.result-hero')).to_be_visible();assert page.evaluate('session.submitReason')=='timeout';results.append('Tải lại bài quá hạn: tự nộp ngay, không đặt lại đồng hồ')
 # Mobile layout and fill-in response.
 page.locator('#result-home').click();page.set_viewport_size({'width':390,'height':844});page.locator('#search').fill('Thái Niên');page.locator('[data-exam="NET06-V1"]').click();page.locator('#start').click();page.locator('#dialog-ok').click();page.locator('[data-pos="16"]').click();page.locator('#response').fill('tích');page.locator('#check').click();expect(page.locator('#feedback')).to_contain_text('Phản hồi');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 page.screenshot(path=str(R/'deliverables/website-mobile.png'),full_page=True)
 results.append('Điện thoại 390px: không tràn ngang, điều hướng và điền khuyết hoạt động')
 # Run every exam's question rendering, including tables, differing option layouts and formulas.
 count=page.evaluate('''()=>{let n=0;for(const e of BANK.exams){session.examId=e.id;session.ids=[...e.question_ids];session.answers={};session.flags={};session.current=0;session.deadline=Date.now()+60000;session.status='active';renderWork();for(let i=0;i<e.question_ids.length;i++){session.current=i;renderQuestion();n++}}return n}''')
 assert count==page.evaluate('BANK.questions.length');results.append('Render toàn bộ câu/bài của hai học kì, không lỗi JavaScript')
 assert not network,network;assert not errors,errors
 results.append('Không có yêu cầu mạng; chạy trực tiếp qua file:// với mạng bị tắt')
 context.close()
 # Storage denied must not prevent a real attempt.
 c=browser.new_context(offline=True);pg=c.new_page();pg.add_init_script("Storage.prototype.setItem=function(){throw new DOMException('Blocked','SecurityError')}");pg.goto(URL);pg.locator('#student').fill('Không lưu');pg.locator('#start').click();pg.locator('#dialog-ok').click();expect(pg.locator('#storage-warning')).to_be_visible();pg.locator('#response').fill('Bài vẫn hoạt động');expect(pg.locator('#progress-copy')).to_have_text('1 / 5');c.close();results.append('Trình duyệt chặn lưu trữ: báo rõ, vẫn làm bài và có thể xuất bản sao')
 browser.close()
(R/'deliverables/website-tests.json').write_text(json.dumps({'status':'passed','checks':results},ensure_ascii=False,indent=2))
print(json.dumps({'status':'passed','checks':results},ensure_ascii=False,indent=2))
