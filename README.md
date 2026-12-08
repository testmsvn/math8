# Toán 8 · Thi thử

Website: **https://testmsvn.github.io/math8/**

Ngân hàng 372 câu/bài thuộc 28 đề/mã đề Toán 8 học kỳ I. Có hai chế độ Ôn luyện và Thi thử, đồng hồ đếm ngược, lưu/khôi phục bài, đánh dấu câu, xác nhận nộp và tự nộp khi hết giờ. Hỗ trợ điện thoại, máy tính bảng và máy tính.

## Chạy website

Mở đường dẫn GitHub Pages ở trên, hoặc tải `index.html` và mở trực tiếp bằng trình duyệt. Tệp tự chứa dữ liệu, ảnh và font toán học nên có thể dùng ngoại tuyến sau khi tải. Dung lượng khoảng 22 MB.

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
