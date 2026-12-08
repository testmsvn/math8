# Học kì 2 — ngân hàng từ 30 đề Word

Đã tải **30 tệp DOCX gốc khác nhau**, kiểm tra ZIP/`word/document.xml` và SHA-256. Nguồn được tìm từ danh mục [đề học kì 2 Toán 8](https://thcs.toanmath.com/de-thi-hk2-toan-8), gồm các năm học 2023–2024, 2024–2025 và 2025–2026.

- 30 đề được chọn, 505 câu/bài; tổng ứng dụng là 58 đề/mã đề và 877 câu/bài.
- Chọn một đề/mã đề hoàn chỉnh trong mỗi tệp Word. Nếu tệp có nhiều mã, các mã còn lại vẫn được giữ trong DOCX gốc; không trộn đáp án giữa mã đề.
- Nội dung Kì 2 lấy từ Word, **không lấy từ OCR PDF**. Các PDF tải trước yêu cầu đổi sang Word không được dùng để tạo câu hỏi Kì 2 trong ứng dụng.
- Công thức MathType/OMML và hình vẽ được kết xuất từ Word thành ảnh nhúng không mất dữ liệu. Bảng và chữ giữ dạng HTML; các ký tự Symbol phổ biến được đổi sang Unicode tương ứng để không phụ thuộc font cũ.

## Tệp

- [30 đề Word gốc, một tệp ZIP](deliverables/30_de_Ki2_Toan8_Word.zip).
- [Nguồn, URL tải và SHA-256](data/hk2-word/sources.json).
- [Ngân hàng Kì 2](data/hk2-word/question-bank.json).
- [Báo cáo kiểm tra](data/hk2-word/validation-report.json).
- [Kết quả kiểm thử ứng dụng](deliverables/hk2-word-tests.json).

`data/hk2-word/W2-xx/source.docx` là Word tải từ nhà xuất bản, không phải PDF đổi tên/chuyển sang Word. `html/` giữ kết xuất Word cùng công thức/hình. `reference.pdf`, khi có, là bản PDF cùng bài đăng để giáo viên đối chiếu bổ sung, không phải nguồn văn bản câu hỏi.

## Những mục cần giáo viên kiểm tra

Word giảm lỗi OCR nhưng không tự bảo đảm đề và đáp án đều đúng. Mọi câu mới vẫn ở trạng thái `needs_review`, chưa bật chấm tự động.

- W2-01: bản Word có đề và phiếu trả lời trống; không coi phiếu trống là đáp án.
- W2-04: phần hướng dẫn và nhãn câu không thống nhất. Giữ nhãn thực tế trong Word và đánh dấu để kiểm tra.
- W2-10: Bài 2 nằm chung đoạn Word với cuối Bài 1; đã tách theo tiêu đề Bài 2 có sẵn, không tự thêm dữ kiện.
- Các hướng dẫn chấm còn ký hiệu font cũ chưa xác minh được liệt kê trong báo cáo. Không tự đoán đáp án hoặc phân bổ điểm thiếu.

## Cấu trúc bổ sung

Mỗi nguồn, đề và câu có `term: 1` hoặc `term: 2`. Câu Word có `content_format: word_html`, `content_html`, `inline_assets` và `source_locator` (chỉ số khối Word sau chuẩn hóa bố cục, không giả định là số trang PDF). `content` là văn bản để tìm kiếm, không chứa đầy đủ các công thức dạng ảnh; giao diện phải dùng `content_html` kèm tài nguyên nhúng.

Đáp án/hướng dẫn chấm của cả đề lưu một lần tại `exams[].explanation`. Câu trỏ tới đó qua `explanation.reference`; chỉ hiển thị phần này sau khi nộp, vì nó có thể gồm lời giải của nhiều câu. `response_parts: ["statement"]` dùng cho đúng/sai một nhận định; đúng/sai bốn ý dùng `["a","b","c","d"]`.

Snapshot Kì 1 được giữ ở `data/hk1/question-bank.json`. Bộ xây dựng Kì 2 hợp nhất từ snapshot đó, giữ nguyên ID và nội dung câu cũ nên bài làm đã lưu có thể tiếp tục.

## Xây dựng lại

Cần LibreOffice Writer/Math, Python, BeautifulSoup, Pillow và requests. Các HTML kết xuất đã được giữ để việc xây dựng lại dùng đúng phiên bản bố cục đã kiểm tra.

```bash
python3 scripts/convert_hk2_word.py
python3 scripts/build_hk2_word_bank.py
python3 scripts/build_website.py
python3 tests/test_hk2_word.py
```

Không chạy lại downloader để ghi đè snapshot nguồn đang dùng nếu chưa cập nhật khoảng khối Word đã kiểm tra trong `build_hk2_word_bank.py`.
