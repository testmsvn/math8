# Website thi thử Toán 8

Bản hiện tại dùng 40 đề Word kèm hướng dẫn chấm, chia đều hai học kì: 303 câu/bài Kì 1 và 357 câu/bài Kì 2. [Nguồn, phạm vi xác minh và cách xây dựng dữ liệu](NGAN_HANG_40_DE.md).

`web/app.html`, `web/style.css`, `web/app.js` được nhúng cùng `data/question-bank.json` và toàn bộ tài nguyên câu hỏi vào `index.html` bằng `scripts/build_website.py`. Công thức/hình/bảng kết xuất từ Word; văn bản JSON phục vụ tìm kiếm không phải bản thay thế hình công thức.

Ứng dụng hỗ trợ chọn học kì, tìm đề, nhập tên/mã, ôn luyện, thi thử, đếm ngược, đánh dấu, điều hướng, lưu/khôi phục localStorage, xác nhận nộp, tự nộp khi hết giờ, xem hướng dẫn riêng từng câu, tải bài làm JSON và in. Không dùng mạng khi làm bài. Nguồn tải Word và trang nguồn được cung cấp riêng.

Chỉ trắc nghiệm A–D có đáp án được chấm tự động. Giao diện ghi rõ điểm trắc nghiệm là điểm thành phần, phần còn lại chờ giáo viên chấm. Tự luận/đúng-sai/trả lời ngắn/điền khuyết được lưu để đối chiếu hướng dẫn gốc, không tự cấp điểm. Đây là ứng dụng luyện tập chạy phía trình duyệt, không có máy chủ thu bài.

Kiểm tra hiện tại: `python3 scripts/validate.py` và `python3 tests/test_rebuild40.py`. Báo cáo: `deliverables/rebuild40-tests.json`.
