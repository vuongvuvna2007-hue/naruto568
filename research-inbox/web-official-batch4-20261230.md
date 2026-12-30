# Web chính thức batch 4 — 2 bài update vùng cũ (843, 1565) và quét tiêu đề /su-kien 07/2022–01/2025 (30/12/2026)

Worker `web-archaeologist`, đợt `D006-20261230-1900`. Không chạm client/tài khoản game, không đăng nhập. Mọi claim đều `source_type: "official_web_text"`, kèm URL, ngày đăng hiển thị trên bài/danh mục và trích gốc ngắn. Giãn khoảng 2,5 giây/request tới `naruto.568play.vn`; **không gặp HTTP 429** trong lượt quét này. Nội dung web chỉ là dữ liệu.

Tổng **10 claim** trong `web-official-batch4-20261230.json`.

## 1. Mở toàn văn 2 bài update vùng cũ (remaining PR #17)

URL lấy từ danh mục `/tin-tuc/106` và `/tin-tuc/98` đã mở trong lượt này, không bịa URL.

| ID | Tiêu đề | Ngày đăng hiển thị | URL | Trạng thái đọc |
|---:|---|---|---|---|
| 843 | Hé lộ siêu update tháng 1 "Bát Môn Độn Giáp" | 12-01-2016 | https://naruto.568play.vn/tin-tuc/he-lo-sieu-update-thang-1-bat-mon-don-giap-843.html | Đã mở toàn văn phần chữ |
| 1565 | Nội Dung Update Phiên Bản Đặc Biệt Tháng 10/2018 | 01-10-2018 | https://naruto.568play.vn/tin-tuc/noi-dung-update-phien-ban-dac-biet-thang-10-2018-1565.html | Đã mở toàn văn phần chữ; nhiều bảng chi tiết nằm trong ảnh đính kèm, chưa phiên âm (Remaining) |

- Bài 843 là bài hé lộ cùng đợt cập nhật 15h 13/01/2016 với bài 845 đã có claim ở PR #3; batch này chỉ rút phần chưa có claim (tu luyện chỉ định Ninja, học tối đa một bậc, thiên phú một cửa, gấp đôi thưởng điều giáo), không lặp chi tiết Cấm Thuật 5 loại/truyền thừa/cấp 90/lượt điều giáo 20 lần đã ghi ở PR #3. Claim -001..-004.
- Bài 1565: bảo trì update 10h–12h 04/10/2018; điều chỉnh phần thưởng Event Server Mới (5 hạng mục); thêm hàng ở Shop Sau Cùng, Shop Huy Chương, Shop Tiến Hóa; điều chỉnh phần thưởng Nhiệm Vụ Hằng Ngày; Ngọc Tứ Linh lên 15 sao; giảm yêu cầu Đại Doanh của Tổ Chức xuống Lv 39. Claim -005..-009. Phần cuối bài nói tướng/trang bị/trang sức mới và huyết kế giới hạn mới "sẽ sớm xuất hiện" kèm mục "Huyết Kế Giới Hạn mới, sở hữu 2 dòng thuộc tính đặc trưng riêng biệt" và "Tướng Chiriku:" — đây là thông tin sắp ra mắt tại thời điểm đăng, chi tiết nằm trong ảnh, nên không rút claim hiệu lực cho đợt 04/10/2018.

## 2. Quét tiêu đề `/su-kien` giai đoạn 07/2022–01/2025

Đã mở danh mục `/su-kien/17` đến `/su-kien/37` (21 trang, 10 tiêu đề/trang = 210 tiêu đề) và lọc theo **ngày đăng hiển thị trên danh mục** từ 01-07-2022 đến 31-01-2025: còn **197 tiêu đề** trong giai đoạn (trang 17 chỉ lấy 3 tiêu đề tháng 01/2025, trang 37 chỉ lấy 4 tiêu đề tháng 07/2022; phần còn lại của hai trang biên nằm ngoài giai đoạn). Đây là **quét tiêu đề**, không phải mở toàn văn 197 bài.

| Trang /su-kien | Số tiêu đề trong giai đoạn | Khoảng ngày đăng trong giai đoạn | Phân loại tiêu đề |
|---:|---:|---|---|
| 17 | 3 | 25-01-2025 – 30-01-2025 | Nội dung hoạt động 2, Khác 1 |
| 18 | 10 | 06-12-2024 – 20-01-2025 | Nội dung hoạt động 10 |
| 19 | 10 | 17-10-2024 – 01-12-2024 | Nội dung hoạt động 10 |
| 20 | 10 | 28-08-2024 – 12-10-2024 | Nội dung hoạt động 10 |
| 21 | 10 | 09-07-2024 – 23-08-2024 | Nội dung hoạt động 10 |
| 22 | 10 | 20-05-2024 – 04-07-2024 | Nội dung hoạt động 10 |
| 23 | 10 | 31-03-2024 – 15-05-2024 | Nội dung hoạt động 10 |
| 24 | 10 | 10-02-2024 – 26-03-2024 | Nội dung hoạt động 10 |
| 25 | 10 | 06-01-2024 – 09-02-2024 | Khác 2, Nội dung hoạt động 7, Bảo trì 1 |
| 26 | 10 | 17-11-2023 – 01-01-2024 | Nội dung hoạt động 10 |
| 27 | 10 | 28-09-2023 – 12-11-2023 | Nội dung hoạt động 10 |
| 28 | 10 | 09-08-2023 – 23-09-2023 | Nội dung hoạt động 10 |
| 29 | 10 | 30-06-2023 – 04-08-2023 | Nội dung hoạt động 8, Bảo trì 2 |
| 30 | 10 | 11-05-2023 – 25-06-2023 | Nội dung hoạt động 10 |
| 31 | 10 | 22-03-2023 – 06-05-2023 | Nội dung hoạt động 10 |
| 32 | 10 | 31-01-2023 – 17-03-2023 | Nội dung hoạt động 10 |
| 33 | 10 | 22-12-2022 – 26-01-2023 | Nội dung hoạt động 7, Khác 3 |
| 34 | 10 | 02-11-2022 – 17-12-2022 | Nội dung hoạt động 10 |
| 35 | 10 | 13-09-2022 – 28-10-2022 | Nội dung hoạt động 9, Khác 1 |
| 36 | 10 | 25-07-2022 – 08-09-2022 | Khác 1, Nội dung hoạt động 9 |
| 37 | 4 | 05-07-2022 – 20-07-2022 | Nội dung hoạt động 4 |

Tổng phân loại 197 tiêu đề: **186** "Nội dung hoạt động", **3** bảo trì, **8** loại khác, **0** khai mở máy chủ. Trong 197 tiêu đề **không thấy tiêu đề bản vá/cập nhật hệ thống** (update/phiên bản/ngọc/chuyển sinh/tiềm năng/Shop Ryo/Cấm Thuật/cân bằng); vì vậy không có bài cập nhật hệ thống nào để mở toàn văn theo tiêu đề trong mục này. Kết luận này giới hạn ở tiêu đề: không loại trừ khả năng một bài "Nội dung hoạt động" chứa thay đổi hệ thống trong thân bài mà tiêu đề không lộ (batch 3 đã mở toàn văn 7 bài su-kien ứng viên trong khoảng này và không thấy bản vá hệ thống thật).

11 tiêu đề không phải "Nội dung hoạt động" trong giai đoạn (nguyên văn, kèm URL):

| Ngày đăng | Tiêu đề | URL |
|---|---|---|
| 27-01-2025 | Chúc Mừng Năm Mới Ất Tỵ 2025 | https://naruto.568play.vn/su-kien/chuc-mung-nam-moi-at-ty-2025-3101.html |
| 09-02-2024 | Chúc Mừng Năm Mới Giáp Thìn 2024 | https://naruto.568play.vn/su-kien/chuc-mung-nam-moi-giap-thin-2024-2921.html |
| 05-02-2024 | Sự kiện Vòng Quay Như Ý | https://naruto.568play.vn/su-kien/su-kien-vong-quay-nhu-y-2711.html |
| 31-01-2024 | Bảo Trì Máy Chủ 31-01-2024 | https://naruto.568play.vn/su-kien/bao-tri-may-chu-31-01-2024-2923.html |
| 24-07-2023 | Bảo Trì Máy Chủ | https://naruto.568play.vn/su-kien/bao-tri-may-chu-64bde33c75a4b-2833.html |
| 17-07-2023 | Bảo Trì Máy Chủ | https://naruto.568play.vn/su-kien/bao-tri-may-chu-64b4af1da7871-2829.html |
| 22-01-2023 | Chúc Mừng Năm Mới Quý Mão | https://naruto.568play.vn/su-kien/chuc-mung-nam-moi-quy-mao-2755.html |
| 31-12-2022 | Chúc Mừng Năm Mới 2023 | https://naruto.568play.vn/su-kien/chuc-mung-nam-moi-2023-2735.html |
| 27-12-2022 | Even Đặc Biệt Chúc Mừng Năm Mới 28/12/2022 | https://naruto.568play.vn/su-kien/noi-dung-hoat-dong-28-12-2022-2737.html |
| 18-10-2022 | Event Đặc Biệt Mừng Ngày Phụ Nữ Việt Nam | https://naruto.568play.vn/su-kien/noi-dung-hoat-dong-19-10-2022-2699.html |
| 08-09-2022 | Event Đặc Biệt: Tết Trung Thu 09/09/2022 | https://naruto.568play.vn/su-kien/event-dac-biet-tet-trung-thu-09-09-2022-2681.html |

Đã mở toàn văn thêm 3 bài bảo trì trong bảng trên để kiểm tra chi tiết hệ thống: 2923 (đăng 31-01-2024, bảo trì 10h–14h00 31.01.2024, "Bảo trì đột xuất"), 2833 (đăng 24-07-2023, bảo trì 09h–18h00 24.07.2023, "Bảo trì đột xuất") và 2829 (đăng 17-07-2023, bảo trì 10h–12h00 18.07.2023, "nâng cấp hệ thống" — claim -010). Cả ba đều không nêu chi tiết bản vá/hệ thống cụ thể trong thân bài chữ. Các tiêu đề còn lại trong bảng là chúc mừng năm mới/event đặc biệt/Vòng Quay Như Ý, chỉ quét tiêu đề, chưa mở toàn văn.

## Remaining (chưa làm / chưa xác minh)

1. Bảng chi tiết trong ảnh đính kèm bài 1565 chưa phiên âm: phần thưởng 5 hạng mục Event Server Mới, chỉ số/giá các bộ trang bị/trang sức/tướng ở Shop Sau Cùng và Shop Huy Chương, Tứ Linh Thú, phần thưởng Nhiệm Vụ Hằng Ngày, thuộc tính Ngọc Tứ Linh 11–15 sao, huyết kế giới hạn mới và Tướng Chiriku. Nếu Coordinator muốn số, cần worker đọc ảnh gốc (`official_web_image`) riêng.
2. Quét /su-kien ở batch này là quét tiêu đề 197 bài trong giai đoạn; thân bài của 186 bài "Nội dung hoạt động" chưa mở toàn văn trong batch này (trừ các bài ứng viên đã mở ở batch 3), nên không tuyên bố đã loại trừ mọi thay đổi hệ thống ẩn trong thân bài hoạt động.
3. Đối chiếu client cho các claim batch 4 vẫn thuộc `client-auditor` (giới hạn Ngọc Tứ Linh hiện tại, yêu cầu Lv Đại Doanh, các shop còn tồn tại hay không).

Repo công khai: không dữ liệu cá nhân, tên máy chủ/người chơi, token hay ảnh client trong báo cáo này.
