# Toán 8 · Thi thử

Website: **https://testmsvn.github.io/math8/**

Ngân hàng **877 câu/bài thuộc 58 đề/mã đề** Toán 8: **Kì 1** có 28 đề/mã đề (372 câu/bài), **Kì 2** có 30 đề từ Word gốc (505 câu/bài). Chuyển học kì bằng nút Kì 1 / Kì 2 ở đầu thư viện. Có hai chế độ Ôn luyện và Thi thử, đồng hồ đếm ngược, lưu/khôi phục bài, đánh dấu câu, xác nhận nộp và tự nộp khi hết giờ. Hỗ trợ điện thoại, máy tính bảng và máy tính.

## Chạy website

Mở đường dẫn GitHub Pages ở trên, hoặc tải `index.html` và mở trực tiếp bằng trình duyệt. Tệp tự chứa dữ liệu, ảnh và font toán học nên có thể dùng ngoại tuyến sau khi tải. Dung lượng khoảng 33 MB.

Bài làm được lưu trên trình duyệt của học sinh, không gửi lên GitHub hoặc máy chủ chấm thi. Ngân hàng còn các mục cần xác minh; kết quả chờ giáo viên chấm, không tự gán điểm. Trong chế độ Thi thử, giao diện chỉ hiện đáp án sau khi nộp; bản ngoại tuyến vẫn chứa dữ liệu đáp án trong mã nguồn.

## Mã nguồn và kiểm thử

Xem [hướng dẫn](WEBSITE.md). Mã giao diện trong `web/`; dữ liệu trong `data/`; thư viện KaTeX và giấy phép trong `vendor/`.

```bash
python3 -m pip install -r requirements-website.txt
python3 scripts/build_website.py
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/test_website.py
```

Các ảnh trang đề/lời giải được dùng bởi website đã giữ trong repository để tái tạo `index.html`. PDF nguồn và bản Word bàn giao được lưu trong dự án gốc; URL nguồn có trong `data/sources.json`.

## GitHub Pages

Xuất bản từ nhánh `main`, thư mục `/`. Tệp `.nojekyll` cho phép phục vụ HTML tĩnh trực tiếp.

## 30 đề Word Kì 2

- [Tải 30 DOCX gốc](deliverables/30_de_Ki2_Toan8_Word.zip)
- [Ngân hàng Kì 2](data/hk2-word/question-bank.json)
- [Danh mục nguồn và SHA-256](data/hk2-word/sources.json)
- [Quy trình và báo cáo](HK2_WORD.md)

Công thức MathType, hình và bảng được trích từ Word, không dùng OCR PDF để tạo câu hỏi Kì 2. Một đề hoàn chỉnh được chọn trong mỗi tệp Word; các mã khác được giữ trong tệp gốc. Câu chưa xác minh đáp án tiếp tục chờ giáo viên chấm.

Để xây dựng lại ngân hàng từ bản kết xuất Word đã lưu:

```bash
python3 scripts/build_hk2_word_bank.py
python3 scripts/build_website.py
python3 tests/test_hk2_word.py
```
