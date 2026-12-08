# Ngân hàng thay thế: 20 bộ mỗi học kì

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
| R1-03 | Kì 1 | [Đề cuối kì 1 Toán 8 Cánh Diều năm 2023 – 2024 phòng GD&ĐT Tuy Phước – Bình Định](https://thcs.toanmath.com/2024/01/de-cuoi-ki-1-toan-8-canh-dieu-nam-2023-2024-phong-gddt-tuy-phuoc-binh-dinh.html) | [Word](data/rebuild-40/R1-03/source.docx) | 17 | 10 |
| R1-06 | Kì 1 | [Đề cuối học kì 1 Toán 8 năm 2023 – 2024 phòng GD&ĐT Bố Trạch – Quảng Bình](https://thcs.toanmath.com/2024/01/de-cuoi-hoc-ki-1-toan-8-nam-2023-2024-phong-gddt-bo-trach-quang-binh.html) | [Word](data/rebuild-40/R1-06/source.docx) | 21 | 10 |
| R1-08 | Kì 1 | [Đề học kỳ 1 Toán 8 năm 2023 – 2024 phòng GD&ĐT Ý Yên – Nam Định](https://thcs.toanmath.com/2024/01/de-hoc-ky-1-toan-8-nam-2023-2024-phong-gddt-y-yen-nam-dinh.html) | [Word](data/rebuild-40/R1-08/source.docx) | 12 | 10 |
| R1-09 | Kì 1 | [Đề học kỳ 1 Toán 8 năm 2023 – 2024 phòng GD&ĐT Hải Hậu – Nam Định](https://thcs.toanmath.com/2024/01/de-hoc-ky-1-toan-8-nam-2023-2024-phong-gddt-hai-hau-nam-dinh.html) | [Word](data/rebuild-40/R1-09/source.doc) | 16 | 10 |
| R1-10 | Kì 1 | [Đề cuối học kì 1 Toán 8 năm 2023 – 2024 phòng GD&ĐT Cẩm Giàng – Hải Dương](https://thcs.toanmath.com/2024/01/de-cuoi-hoc-ki-1-toan-8-nam-2023-2024-phong-gddt-cam-giang-hai-duong.html) | [Word](data/rebuild-40/R1-10/source.docx) | 17 | 10 |
| R1-11 | Kì 1 | [Đề cuối học kì 1 Toán 8 năm 2023 – 2024 phòng GD&ĐT Chí Linh – Hải Dương](https://thcs.toanmath.com/2024/01/de-cuoi-hoc-ki-1-toan-8-nam-2023-2024-phong-gddt-chi-linh-hai-duong.html) | [Word](data/rebuild-40/R1-11/source.docx) | 17 | 10 |
| R1-12 | Kì 1 | [Đề học kì 1 Toán 8 năm 2023 – 2024 phòng GD&ĐT Nghĩa Hưng – Nam Định](https://thcs.toanmath.com/2024/01/de-hoc-ki-1-toan-8-nam-2023-2024-phong-gddt-nghia-hung-nam-dinh.html) | [Word](data/rebuild-40/R1-12/source.docx) | 20 | 10 |
| R1-13 | Kì 1 | [Đề học kỳ 1 Toán 8 năm 2023 – 2024 phòng GD&ĐT Hà Trung – Thanh Hóa](https://thcs.toanmath.com/2023/12/de-hoc-ky-1-toan-8-nam-2023-2024-phong-gddt-ha-trung-thanh-hoa.html) | [Word](data/rebuild-40/R1-13/source.docx) | 6 | 10 |
| R1-14 | Kì 1 | [Đề học kỳ 1 Toán 8 năm 2023 – 2024 phòng GD&ĐT Thanh Trì – Hà Nội](https://thcs.toanmath.com/2023/12/de-hoc-ky-1-toan-8-nam-2023-2024-phong-gddt-thanh-tri-ha-noi.html) | [Word](data/rebuild-40/R1-14/source.docx) | 13 | 10 |
| R1-16 | Kì 1 | [Đề cuối học kì 1 Toán 8 năm 2024 – 2025 phòng GD&ĐT Kỳ Anh – Hà Tĩnh](https://thcs.toanmath.com/2025/01/de-cuoi-hoc-ki-1-toan-8-nam-2024-2025-phong-gddt-ky-anh-ha-tinh.html) | [Word](data/rebuild-40/R1-16/source.docx) | 17 | 10 |
| R1-18 | Kì 1 | [Đề cuối học kỳ 1 Toán 8 năm 2024 – 2025 phòng GD&ĐT Kinh Môn – Hải Dương](https://thcs.toanmath.com/2025/01/de-cuoi-hoc-ky-1-toan-8-nam-2024-2025-phong-gddt-kinh-mon-hai-duong.html) | [Word](data/rebuild-40/R1-18/source.docx) | 17 | 10 |
| R1-19 | Kì 1 | [Đề cuối học kì 1 Toán 8 năm 2024 – 2025 phòng GD&ĐT Kim Thành – Hải Dương](https://thcs.toanmath.com/2025/01/de-cuoi-hoc-ki-1-toan-8-nam-2024-2025-phong-gddt-kim-thanh-hai-duong.html) | [Word](data/rebuild-40/R1-19/source.docx) | 16 | 10 |
| R1-20 | Kì 1 | [Đề học kì 1 Toán 8 năm 2024 – 2025 phòng GD&ĐT Lập Thạch – Vĩnh Phúc](https://thcs.toanmath.com/2025/01/de-hoc-ki-1-toan-8-nam-2024-2025-phong-gddt-lap-thach-vinh-phuc.html) | [Word](data/rebuild-40/R1-20/source.docx) | 13 | 10 |
| R1-22 | Kì 1 | [Đề học kỳ 1 Toán 8 năm 2024 – 2025 phòng GD&ĐT Hải Hậu – Nam Định](https://thcs.toanmath.com/2024/12/de-hoc-ky-1-toan-8-nam-2024-2025-phong-gddt-hai-hau-nam-dinh.html) | [Word](data/rebuild-40/R1-22/source.doc) | 13 | 10 |
| R1-23 | Kì 1 | [Đề học kì 1 Toán 8 năm 2024 – 2025 phòng GD&ĐT Thạch Thất – Hà Nội](https://thcs.toanmath.com/2024/12/de-hoc-ki-1-toan-8-nam-2024-2025-phong-gddt-thach-that-ha-noi.html) | [Word](data/rebuild-40/R1-23/source.docx) | 17 | 10 |
| R1-25 | Kì 1 | [Đề học kì 1 Toán 8 năm 2023 – 2024 trường THCS Thanh Quan – Hà Nội](https://thcs.toanmath.com/2024/01/de-hoc-ki-1-toan-8-nam-2023-2024-truong-thcs-thanh-quan-ha-noi.html) | [Word](data/rebuild-40/R1-25/source.docx) | 6 | 10 |
| R1-27 | Kì 1 | [Đề học kì 1 Toán 8 năm 2023 – 2024 trường THCS Quang Trung – Nam Định](https://thcs.toanmath.com/2024/01/de-hoc-ki-1-toan-8-nam-2023-2024-truong-thcs-quang-trung-nam-dinh.html) | [Word](data/rebuild-40/R1-27/source.docx) | 16 | 10 |
| R1-28 | Kì 1 | [Đề cuối kì 1 Toán 8 năm 2023 – 2024 trường THCS Ngô Gia Tự – Hà Nội](https://thcs.toanmath.com/2024/01/de-cuoi-ki-1-toan-8-nam-2023-2024-truong-thcs-ngo-gia-tu-ha-noi.html) | [Word](data/rebuild-40/R1-28/source.docx) | 17 | 10 |
| R1-30 | Kì 1 | [Đề cuối học kỳ 1 Toán 8 năm 2023 – 2024 trường TH&THCS Lê Quý Đôn – Thái Bình](https://thcs.toanmath.com/2023/12/de-cuoi-hoc-ky-1-toan-8-nam-2023-2024-truong-ththcs-le-quy-don-thai-binh.html) | [Word](data/rebuild-40/R1-30/source.doc) | 18 | 10 |
| R1-32 | Kì 1 | [Đề cuối học kì 1 Toán 8 năm 2023 – 2024 trường THCS Tam Hiệp – Hà Nội](https://thcs.toanmath.com/2023/12/de-cuoi-hoc-ki-1-toan-8-nam-2023-2024-truong-thcs-tam-hiep-ha-noi.html) | [Word](data/rebuild-40/R1-32/source.doc) | 14 | 10 |
| R2-01 | Kì 2 | [Đề học kỳ 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT thành phố Thái Bình](https://thcs.toanmath.com/2024/06/de-hoc-ky-2-toan-8-nam-2023-2024-phong-gddt-thanh-pho-thai-binh.html) | [Word](data/rebuild-40/R2-01/source.docx) | 16 | 10 |
| R2-02 | Kì 2 | [Đề cuối học kì 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Chí Linh – Hải Dương](https://thcs.toanmath.com/2024/06/de-cuoi-hoc-ki-2-toan-8-nam-2023-2024-phong-gddt-chi-linh-hai-duong.html) | [Word](data/rebuild-40/R2-02/source.docx) | 18 | 10 |
| R2-03 | Kì 2 | [Đề cuối học kỳ 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Kinh Môn – Hải Dương](https://thcs.toanmath.com/2024/06/de-cuoi-hoc-ky-2-toan-8-nam-2023-2024-phong-gddt-kinh-mon-hai-duong.html) | [Word](data/rebuild-40/R2-03/source.docx) | 17 | 10 |
| R2-04 | Kì 2 | [Đề học kì 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Vũ Thư – Thái Bình](https://thcs.toanmath.com/2024/06/de-hoc-ki-2-toan-8-nam-2023-2024-phong-gddt-vu-thu-thai-binh.html) | [Word](data/rebuild-40/R2-04/source.docx) | 17 | 10 |
| R2-05 | Kì 2 | [Đề cuối học kì 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Ân Thi – Hưng Yên](https://thcs.toanmath.com/2024/06/de-cuoi-hoc-ki-2-toan-8-nam-2023-2024-phong-gddt-an-thi-hung-yen.html) | [Word](data/rebuild-40/R2-05/source.docx) | 29 | 10 |
| R2-06 | Kì 2 | [Đề cuối học kì 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Mỹ Hào – Hưng Yên](https://thcs.toanmath.com/2024/06/de-cuoi-hoc-ki-2-toan-8-nam-2023-2024-phong-gddt-my-hao-hung-yen.html) | [Word](data/rebuild-40/R2-06/source.docx) | 29 | 10 |
| R2-07 | Kì 2 | [Đề học kì 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Tiền Hải – Thái Bình](https://thcs.toanmath.com/2024/06/de-hoc-ki-2-toan-8-nam-2023-2024-phong-gddt-tien-hai-thai-binh.html) | [Word](data/rebuild-40/R2-07/source.docx) | 17 | 10 |
| R2-09 | Kì 2 | [Đề học kỳ 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Đan Phượng – Hà Nội](https://thcs.toanmath.com/2024/06/de-hoc-ky-2-toan-8-nam-2023-2024-phong-gddt-dan-phuong-ha-noi.html) | [Word](data/rebuild-40/R2-09/source.docx) | 13 | 10 |
| R2-10 | Kì 2 | [Đề học kì 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Hưng Hà – Thái Bình](https://thcs.toanmath.com/2024/05/de-hoc-ki-2-toan-8-nam-2023-2024-phong-gddt-hung-ha-thai-binh.html) | [Word](data/rebuild-40/R2-10/source.docx) | 16 | 10 |
| R2-12 | Kì 2 | [Đề học kì 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Vụ Bản – Nam Định](https://thcs.toanmath.com/2024/05/de-hoc-ki-2-toan-8-nam-2023-2024-phong-gddt-vu-ban-nam-dinh.html) | [Word](data/rebuild-40/R2-12/source.docx) | 13 | 10 |
| R2-13 | Kì 2 | [Đề học kì 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Thanh Trì – Hà Nội](https://thcs.toanmath.com/2024/05/de-hoc-ki-2-toan-8-nam-2023-2024-phong-gddt-thanh-tri-ha-noi.html) | [Word](data/rebuild-40/R2-13/source.docx) | 13 | 10 |
| R2-14 | Kì 2 | [Đề học kỳ 2 Toán 8 năm 2023 – 2024 phòng GD&ĐT Vĩnh Bảo – Hải Phòng](https://thcs.toanmath.com/2024/05/de-hoc-ky-2-toan-8-nam-2023-2024-phong-gddt-vinh-bao-hai-phong.html) | [Word](data/rebuild-40/R2-14/source.doc) | 20 | 10 |
| R2-18 | Kì 2 | [Đề cuối kì 2 Toán 8 năm 2023 – 2024 trường THCS Huỳnh Thúc Kháng – Đà Nẵng](https://thcs.toanmath.com/2024/06/de-cuoi-ki-2-toan-8-nam-2023-2024-truong-thcs-huynh-thuc-khang-da-nang.html) | [Word](data/rebuild-40/R2-18/source.docx) | 17 | 10 |
| R2-29 | Kì 2 | [Đề cuối kỳ 2 Toán 8 năm 2024 – 2025 trường THCS Trần Hưng Đạo – Quảng Nam](https://thcs.toanmath.com/2025/05/de-cuoi-ky-2-toan-8-nam-2024-2025-truong-thcs-tran-hung-dao-quang-nam.html) | [Word](data/rebuild-40/R2-29/source.docx) | 18 | 10 |
| R2-20 | Kì 2 | [Đề cuối học kì 2 Toán 8 năm 2023 – 2024 trường THCS Hoàng Diệu – Hải Phòng](https://thcs.toanmath.com/2024/06/de-cuoi-hoc-ki-2-toan-8-nam-2023-2024-truong-thcs-hoang-dieu-hai-phong.html) | [Word](data/rebuild-40/R2-20/source.docx) | 20 | 10 |
| R2-21 | Kì 2 | [Đề học kì 2 Toán 8 năm 2023 – 2024 trường THCS Tam Dương – Vĩnh Phúc](https://thcs.toanmath.com/2024/06/de-hoc-ki-2-toan-8-nam-2023-2024-truong-thcs-tam-duong-vinh-phuc.html) | [Word](data/rebuild-40/R2-21/source.docx) | 14 | 10 |
| R2-22 | Kì 2 | [Đề cuối học kỳ 2 Toán 8 năm 2023 – 2024 trường THCS Đống Đa – Hà Nội](https://thcs.toanmath.com/2024/06/de-cuoi-hoc-ky-2-toan-8-nam-2023-2024-truong-thcs-dong-da-ha-noi.html) | [Word](data/rebuild-40/R2-22/source.docx) | 13 | 10 |
| R2-26 | Kì 2 | [Đề cuối học kì 2 Toán 8 năm 2024 – 2025 trường Lê Hồng Phong – Quảng Nam](https://thcs.toanmath.com/2025/05/de-cuoi-hoc-ki-2-toan-8-nam-2024-2025-truong-le-hong-phong-quang-nam.html) | [Word](data/rebuild-40/R2-26/source.docx) | 17 | 10 |
| R2-27 | Kì 2 | [Đề cuối học kỳ 2 Toán 8 năm 2024 – 2025 trường THCS Nguyễn Du – Lâm Đồng](https://thcs.toanmath.com/2025/05/de-cuoi-hoc-ky-2-toan-8-nam-2024-2025-truong-thcs-nguyen-du-lam-dong.html) | [Word](data/rebuild-40/R2-27/source.docx) | 22 | 10 |
| R2-28 | Kì 2 | [Đề cuối kì 2 Toán 8 năm 2024 – 2025 trường THCS Nguyễn Công Trứ – Đà Nẵng](https://thcs.toanmath.com/2025/05/de-cuoi-ki-2-toan-8-nam-2024-2025-truong-thcs-nguyen-cong-tru-da-nang.html) | [Word](data/rebuild-40/R2-28/source.docx) | 18 | 10 |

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
