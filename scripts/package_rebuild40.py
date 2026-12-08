"""Package the selected, original Word exam/marking-guide pairs and provenance."""
import json,zipfile,html,collections
from pathlib import Path
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[1];D=R/'data/rebuild-40';B=json.loads((R/'data/question-bank.json').read_text());assert B['version']=='math8-reviewed40-v2'
Q=B['questions'];sources=B['sources'];issues=[{'question_id':q['id'],'issues':q['review']['issues']} for q in Q if q['review']['issues']]
report={'generated_at':datetime.now(timezone.utc).isoformat(),'exams_per_term':dict(collections.Counter(e['term'] for e in B['exams'])),'questions_per_term':dict(collections.Counter(q['term'] for q in Q)),'question_types':dict(collections.Counter(q['type'] for q in Q)),'source_count':40,'auto_gradable_mc':sum(q['auto_gradable'] for q in Q),'all_exam_totals_equal_10':all(abs(e['total_score']-10)<1e-8 for e in B['exams']),'primary_publication_independently_verified':False,'source_policy':'Institution identified in the Word paper; downloaded from ToanMath republications, not represented as primary official websites.','specific_review_notes':issues,'metadata_notes':['Topic and cognitive-level labels left null where no question-level source mapping was verified.','Question text is indexed for search. The word_render images are authoritative for formulas, diagrams and tables.','Rows in marking guides with misnumbered labels are matched by content and documented in scripts/rebuild40_spec.py and build_rebuild40.py.','Only exact multiple-choice answers are auto-graded. All other question types require teacher assessment.']}
(D/'validation-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));(D/'sources.json').write_text(json.dumps(sources,ensure_ascii=False,indent=2))
for term in [1,2]:
 ss=[s for s in sources if s['term']==term];bank={**B,'sources':ss,'exams':[e for e in B['exams'] if e['term']==term],'questions':[q for q in Q if q['term']==term]}
 (D/f'question-bank-ki{term}.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2))
 with zipfile.ZipFile(R/f'deliverables/20_de_Ki{term}_Toan8_Word_HDC.zip','w',zipfile.ZIP_DEFLATED) as z:
  for s in ss:z.write(R/s['file'],s['id']+Path(s['file']).suffix)
  z.writestr('NGUON_VA_SHA256.json',json.dumps(ss,ensure_ascii=False,indent=2))
  z.writestr('DOC_TRUOC.txt','20 tệp Word gốc, có đề và hướng dẫn chấm. Một đề/mã đề hoàn chỉnh được chọn từ mỗi tệp để đưa vào ứng dụng. Tệp có thể có thêm ma trận hoặc mã đề khác. Nguồn đăng lại: THCS.ToanMath.com; xem NGUON_VA_SHA256.json. Không phải các tệp được xác nhận tải trực tiếp từ website đơn vị ra đề.')
rows=[]
for e in B['exams']:
 s=next(s for s in sources if s['id']==e['source_id']);rows.append(f"| {e['id']} | Kì {e['term']} | [{s['title']}]({s['article_url']}) | [Word]({s['file']}) | {len(e['question_ids'])} | 10 |")
(R/'NGAN_HANG_40_DE.md').write_text('''# Ngân hàng thay thế: 20 bộ mỗi học kì

40 tệp Word gốc (.doc/.docx) có đề kiểm tra và hướng dẫn chấm; 660 câu/bài. Một đề/mã đề hoàn chỉnh được chọn trong mỗi tệp, không trộn mã đề. Bản cũ không còn trong danh sách làm bài.

## Nguồn và phạm vi xác minh

Đề mang thông tin trường/phòng GD&ĐT trong Word, tải từ các bài đăng trên **THCS.ToanMath.com**. Đây là nguồn đăng lại chuyên Toán, không phải website công bố trực tiếp của từng đơn vị. Chưa xác minh độc lập đủ 40 bản từ website đơn vị ra đề; không coi tên trường hoặc chữ “chính thức” trong tệp là chứng nhận xuất xứ. Mỗi nguồn lưu URL bài đăng, URL Word, chữ ký định dạng và SHA-256.

Các bộ thiếu hướng dẫn chấm, sai tổng điểm, hướng dẫn không khớp loại câu hoặc có lỗi rõ ràng đã được loại trong `data/rebuild-40/import-audit.json`. Những sai nhãn/ô gộp còn lại trong hướng dẫn được giữ nguyên và ghi chú theo câu. Một hướng dẫn có ký hiệu font cũ chưa hiển thị đúng (R2-20); các câu liên quan được đánh dấu, không dùng tự chấm.

## Dữ liệu và chấm bài

- Mỗi đề đủ 10 điểm; mỗi câu có ID, học kì, loại, điểm, vị trí nguồn và đáp án/hướng dẫn tương ứng.
- Công thức, hình và bảng của câu hỏi hiển thị qua kết xuất từ Word, không qua OCR. Các biểu đồ dùng chung được bổ sung vào từng câu liên quan. Không khẳng định toàn bộ công thức đã được chuyển thành LaTeX có thể tìm kiếm.
- Chỉ trắc nghiệm A–D có đáp án nguồn rõ ràng được chấm tự động. Điểm này là điểm thành phần; tự luận, đúng/sai, điền khuyết và trả lời ngắn dùng hướng dẫn chấm của từng câu, cần giáo viên đánh giá.
- Một số bản nguồn tô đỏ chữ cái đáp án trong phần đề. Bản hiển thị đã chuyển riêng các chữ cái đó về đen để không gợi đáp án; giữ nguyên Word gốc và màu biểu đồ.
- `topic`/`level` để null khi chưa có đối chiếu chắc chắn với ma trận; không tự gán mức độ nhận thức.
- Phiên bài làm cũ giữ nguyên ở khóa lưu trữ cũ. Bản mới dùng khóa riêng vì các đề/câu đã được thay thế.

## Tải dữ liệu

- [20 bộ Kì 1, Word kèm hướng dẫn chấm](deliverables/20_de_Ki1_Toan8_Word_HDC.zip)
- [20 bộ Kì 2, Word kèm hướng dẫn chấm](deliverables/20_de_Ki2_Toan8_Word_HDC.zip)
- [Ngân hàng hợp nhất](data/question-bank.json)
- [Báo cáo dữ liệu](data/rebuild-40/validation-report.json)
- [Kết quả kiểm thử](deliverables/rebuild40-tests.json)

| Mã | Học kì | Nguồn đăng lại | Tệp gốc | Câu/bài | Điểm |
|---|---|---|---|---:|---:|
'''+ '\n'.join(rows)+'''

## Xây dựng lại

Dùng các bản nguồn và khoảng trích đã lưu, không tự ghi đè Word khi URL thay đổi. Cần Python, LibreOffice Writer/Math, Pillow, BeautifulSoup, PyMuPDF và Playwright Chromium.

```bash
python3 scripts/render_rebuild40.py
python3 scripts/build_rebuild40.py
# Chỉ thay data/question-bank.json bằng draft-bank.json khi import-audit.json không còn errors.
python3 scripts/build_website.py
python3 tests/test_rebuild40.py
python3 scripts/package_rebuild40.py
```
''')
# A current teacher-facing source index, replacing the stale HK1-only viewer.
trows=''.join(f'<tr><td>{e["id"]}</td><td>Kì {e["term"]}</td><td>{html.escape(e["title"])}</td><td>{len(e["question_ids"])}</td><td>10</td><td><a href="{html.escape(e["word_file"])}">Word gốc</a> · <a href="{html.escape(e["source_url"])}">Nguồn đăng lại</a></td></tr>' for e in B['exams'])
(R/'teacher-review.html').write_text('<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Đối chiếu 40 đề Toán 8</title><style>body{font:16px system-ui;max-width:1200px;margin:40px auto;padding:20px;color:#183d39}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:12px;text-align:left}a{color:#08796c}.scroll{overflow:auto}</style><h1>40 đề Word và hướng dẫn chấm</h1><p>20 bộ mỗi học kì · 660 câu/bài. Nguồn đăng lại: ToánMath. Chưa xác minh độc lập đủ 40 bản trên website đơn vị ra đề.</p><p><a href="index.html">Về ứng dụng</a> · <a href="NGAN_HANG_40_DE.md">Phạm vi kiểm tra và ghi chú nguồn</a> · <a href="data/rebuild-40/validation-report.json">Báo cáo kiểm tra</a></p><p>Chấm tự động chỉ áp dụng cho trắc nghiệm có đáp án A–D. Các phần khác dùng hướng dẫn chấm để giáo viên đối chiếu. Ký hiệu font cũ trong hướng dẫn R2-20 cần kiểm tra ở Word gốc.</p><div class="scroll"><table><tr><th>Mã</th><th>Kì</th><th>Đề</th><th>Câu/bài</th><th>Điểm</th><th>Đối chiếu</th></tr>'+trows+'</table></div></html>')
print(json.dumps({k:report[k] for k in ['exams_per_term','questions_per_term','auto_gradable_mc']},ensure_ascii=False))
