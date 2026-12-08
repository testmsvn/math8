# Toán 8 · Thi thử

Mở **index.html** trực tiếp bằng Chrome, Edge, Firefox hoặc Safari hiện đại. Chỉ cần sao chép tệp này sang máy khác; ngân hàng JSON, các ảnh trang đề/lời giải và công thức Word, bộ hiển thị KaTeX và font đều đã nhúng sẵn. Không có yêu cầu mạng khi sử dụng. Tệp khoảng 33 MB nên lần mở đầu có thể chậm hơn trang web thông thường.

## Sử dụng

1. Nhập tên hoặc mã học sinh, tìm/chọn **Kì 1** (28 đề/mã đề) hoặc **Kì 2** (30 đề từ Word), rồi chọn đề.
2. Chọn **Ôn luyện** hoặc **Thi thử**, thời gian 90/45/15 phút. 90 phút là lựa chọn mặc định; thời lượng ngắn là tùy chọn luyện tập, không sửa đề gốc.
3. Đọc hướng dẫn rồi bắt đầu. Câu/bài có nhiều ý giữ chung một mục; ghi nhãn từng ý trong ô trả lời.
4. Dùng danh sách số câu hoặc nút trước/sau để chuyển câu. Dấu cờ ghi nhớ các câu cần xem lại. Tiến trình chỉ tính hoàn thành khi đã trả lời; câu đúng/sai cần chọn đủ các nhận định trong đề (một hoặc bốn ý).
5. Ôn luyện cho xem phản hồi riêng câu đã trả lời; Thi thử chỉ hiển thị đáp án khi nộp. Ảnh hướng dẫn chấm toàn đề chỉ có trong phần xem lại sau khi nộp.
6. Nộp bài có xác nhận và thông báo câu bỏ trống/đánh dấu. Khi hết giờ, hệ thống tự nộp, đóng hộp thoại đang mở và khóa bài.
7. Tải bài làm JSON để chuyển cho giáo viên hoặc in bản xem lại. Bản JSON tải xuống không chứa khóa đáp án của ngân hàng.

Câu trả lời và thời điểm hết giờ được lưu vào `localStorage` sau mỗi thay đổi. Tải lại trang hoặc quay về thư viện vẫn tiếp tục thời gian cũ. Khi mở lại một bài đã hết giờ, bài tự nộp ngay. Nếu trình duyệt không cho lưu trên thiết bị, thông báo hiện rõ và vẫn có thể tải bản sao bài làm. Dữ liệu gắn với trình duyệt/vị trí mở tệp; đổi thiết bị hoặc đổi vị trí tệp có thể không truy cập cùng bản lưu. Chỉ giữ một bài làm gần nhất; bắt đầu bài khác có thông báo thay thế bản lưu.

## Nội dung và điểm số

Website dùng đủ 877 mục câu/bài (372 Kì 1, 505 Kì 2) trong `data/question-bank.json`. Giữ bảng cấu trúc, công thức LaTeX của ba đề mẫu và ảnh gốc của các câu. Với các đề internet có OCR chưa xác minh, ảnh đề gốc được mở sẵn để đối chiếu. Mỗi ảnh có thể chứa nhiều câu của cùng đề, đúng như trang PDF; có nút phóng to.

Tất cả câu trong snapshot hiện tại có `auto_gradable=false`. Vì vậy website **không tự gán điểm hoặc kết luận đúng/sai**. Phản hồi ôn luyện hiển thị đáp án nguồn đã gán; câu thiếu hoặc lỗi đáp án được báo cần giáo viên xác nhận. Kết quả ghi số mục trả lời, thời gian thực tế, câu bỏ trống, nội dung đã nhập và trạng thái chờ chấm. Điều này giữ đúng các giới hạn dữ liệu đã phát hiện ở Câu lệnh 01.

Đây là ứng dụng luyện/thi thử ngoại tuyến: đáp án ẩn trong giao diện trước khi nộp, nhưng nằm trong tệp HTML để có thể hoạt động ngoại tuyến. Nếu cần tổ chức kiểm tra bảo mật, tài khoản nhiều học sinh và gửi bài tập trung, cần thêm máy chủ giữ đáp án và nhận bài. Bản hiện tại lưu dữ liệu trên thiết bị, không gửi thông tin học sinh ra ngoài.

## Mã nguồn và xây dựng

- `web/app.html`: khung trang và điểm nhúng tài nguyên.
- `web/style.css`: giao diện responsive cho máy tính, máy tính bảng và điện thoại.
- `web/app.js`: thư viện đề, phiên làm bài, đồng hồ, lưu/khôi phục, phản hồi, nộp bài, kết quả.
- `scripts/build_website.py`: tạo `index.html` độc lập từ ngân hàng và ảnh hiện tại.
- `vendor/`: KaTeX 0.16.22, font và giấy phép MIT; đã giữ bản cục bộ để xây dựng lại không cần tải khi cache đầy đủ.
- `teacher-review.html`: giữ lại trình xem giáo viên ở Câu lệnh 01.

```bash
python3 -m pip install -r requirements-website.txt
python3 scripts/build_website.py
```

Bước xây dựng lần đầu tải KaTeX/font nếu chưa có trong `vendor/`. Việc **sử dụng tệp HTML đã tạo hoàn toàn ngoại tuyến**. `Pillow` dùng để nén ảnh WebP; ảnh gốc PNG và PDF trong dự án được giữ nguyên.

## Kiểm thử

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/test_website.py
```

Bài kiểm thử mở trực tiếp `file://` trong Chromium với mạng bị tắt, kiểm tra toàn bộ câu/bài; thử quy trình làm bài, lưu/khôi phục, phản hồi, năm dạng câu, hết giờ, tải JSON, trường hợp bị chặn lưu trữ và giao diện điện thoại. Kết quả: `deliverables/website-tests.json`. Ảnh giao diện: `deliverables/website-desktop.png`, `deliverables/website-mobile.png`.

## Cập nhật Kì 2

Chi tiết 30 nguồn Word, cấu trúc nội dung công thức và quy trình nhập tại [HK2_WORD.md](HK2_WORD.md). Kiểm thử riêng: `python3 tests/test_hk2_word.py`.
