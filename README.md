# Toán 8 — 20 bộ đề mỗi học kì

Website: **https://testmsvn.github.io/math8/**

Ngân hàng thay thế gồm **40 đề Word kèm hướng dẫn chấm**, **660 câu/bài**:

- Kì 1: 20 đề, 303 câu/bài.
- Kì 2: 20 đề, 357 câu/bài.
- 450 câu trắc nghiệm chấm tự động theo đáp án nguồn; các phần khác dùng hướng dẫn chấm riêng của từng câu.

Đề mang tên trường/phòng GD&ĐT và được tải từ **THCS.ToanMath.com**, là nguồn đăng lại. Chưa xác minh độc lập đủ 40 bản trên website đơn vị ra đề. Các vấn đề về nhãn câu, ô bảng và ký hiệu nguồn được ghi rõ trong [báo cáo và danh sách 40 nguồn](NGAN_HANG_40_DE.md); không tuyên bố tài liệu đã được chứng nhận đúng tuyệt đối.

## Sử dụng

Chọn **Kì 1** hoặc **Kì 2**, chọn đề, nhập tên/mã học sinh và chọn Ôn luyện hoặc Thi thử. Bài làm tự lưu trên thiết bị, đồng hồ tiếp tục chạy sau khi tải lại trang, tự nộp khi hết giờ. Thi thử chỉ hiện đáp án sau khi nộp.

`index.html` nhúng ngân hàng, công thức, hình và các tài nguyên cần để làm bài. Có thể tải file và mở trực tiếp ngoại tuyến. Tệp khoảng 18 MB nên lần mở đầu có thể mất thời gian. Liên kết tải Word/nguồn cần mạng hoặc thư mục dự án đi kèm.

## Tải tài liệu

- [20 bộ Kì 1 — Word và hướng dẫn chấm](deliverables/20_de_Ki1_Toan8_Word_HDC.zip)
- [20 bộ Kì 2 — Word và hướng dẫn chấm](deliverables/20_de_Ki2_Toan8_Word_HDC.zip)
- [Ngân hàng JSON](data/question-bank.json)
- [Trang đối chiếu dành cho giáo viên](https://testmsvn.github.io/math8/teacher-review.html)
- [Kết quả kiểm thử](deliverables/rebuild40-tests.json)

## Xây dựng và kiểm tra

```bash
python3 scripts/build_website.py
python3 scripts/validate.py
python3 tests/test_rebuild40.py
```

Cần Python, các thư viện trong `requirements-website.txt` và Playwright Chromium để kiểm thử trình duyệt. Kết xuất lại Word cần LibreOffice Writer/Math. Xem [quy trình dữ liệu](NGAN_HANG_40_DE.md).

GitHub Pages xuất bản từ nhánh `main`, thư mục gốc `/`. Bài làm lưu ở trình duyệt, không gửi về máy chủ. Ngân hàng mới dùng khóa lưu riêng; không ghi đè bản lưu của ngân hàng cũ.
