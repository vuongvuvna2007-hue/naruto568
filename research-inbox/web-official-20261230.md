# Web chính thức — bản vá và cẩm nang còn thiếu (quét một phần, 30/12/2026)

## Phạm vi và giới hạn lượt quét

- Chỉ đọc chữ công khai tại `https://naruto.568play.vn`; không đăng nhập, không vào client/tài khoản game, không nghiên cứu cộng đồng, không trích chỉ số trong ảnh bài 2085/2091.
- Mọi claim trong tệp JSON kèm theo đều có `source_type: "official_web_text"`, URL chính xác, ngày đăng (hoặc `null` khi trang đã đọc không hiển thị ngày đăng), ngày hiệu lực tách riêng và câu hỏi kiểm chứng client.
- **Sửa theo QA D001 (đợt D002, 30/12/2026):** mỗi claim đã được tách/hạ vế hoặc mở rộng `quote` để mọi số/ngày/điều kiện/phủ định trong claim đều nằm trong trích gốc kèm theo; bổ sung claim `-018` (Vòng Quay bài 3473), `-019` (Đập Trứng bài 3473, tách khỏi đợt bài 3483) và `-020` (Nạp Thẻ Trả Lễ bài 3479). Tổng số claim: **20** (trước đây 17). `accessed_at` trong JSON là **dấu thời gian theo lô** của lượt quét/kiểm lại ngày 30/12/2026, không phải giờ đọc từng bài (ghi rõ ở trường `accessed_at_note` từng claim). Với bài 845, `effective_date: 2016-01-13` lấy từ nội dung bài (“Thời gian cập nhật: 15h ngày 13/01/2016”), không phải ngày đăng; `published_at: null` vì bản chữ đã đọc không hiển thị ngày đăng (trường `effective_date_note`).
- Lượt quét bị dừng sau khi gặp **HTTP 429** tại `https://naruto.568play.vn/tin-tuc/28`; không retry và không đổi đường vòng. Vì vậy báo cáo này **không tuyên bố đã quét hết** bất kỳ nhóm nào ngoài inventory tháng 12/2026 nhìn thấy trên trang chủ/danh mục.
- Tên/ID máy chủ, nickname, bang hội, VIP cá nhân, số dư, đội hình và dữ liệu riêng không được đưa vào báo cáo. Các bài khai mở máy chủ chỉ được đếm theo ID bài và ngày đăng.

## Inventory theo nhóm

| Nhóm | Đã quét/nhận diện | Đã đọc toàn văn | Đọc một phần | Chưa đọc/lỗi | Ghi chú |
|---|---:|---:|---:|---:|---|
| Tin tức & Sự kiện 12/2026 | 15 bài trên trang chủ/danh mục | 11 | 1 (bài 3473, dòng 0–455/484) | 3 bài hoạt động chưa đọc do 429 | Bài mới nhất thấy được là 3485, đăng 29/12/2026; không thấy bài mới hơn tính đến 30/12/2026, nhưng chưa loại trừ bài ẩn ngoài danh mục |
| Bản vá 07/2022–01/2025: ngọc, chuyển sinh, tiềm năng, Shop Ryo, Cấm Thuật, cân bằng tướng | 29 tiêu đề trong phạm vi tại các trang danh mục đã chạm; 16 URL ứng viên từ tìm kiếm — **hai tập này chưa được đối chiếu giao nhau** trong lượt quét gốc: 29 là tiêu đề thấy trên danh mục đã chạm, 16 là URL từ tìm kiếm, chưa ghi được bao nhiêu URL trong 16 trùng với 29 tiêu đề, nên **không cộng thành 45** và không suy tổng số bài duy nhất; giao tập/hợp tập còn chưa xác định | 0 | 0 | 429 tại `/tin-tuc/28`; 3 URL tìm kiếm nội bộ trả 403 | Chưa tạo claim từ snippet; khoảng cần quét tiếp xấp xỉ `/tin-tuc/42` → `/tin-tuc/21` |
| Cẩm nang Lv21–69 và vùng bài ID 80–177 | Danh mục `/cam-nang` hiển thị 2 bài cẩm nang chung; chưa phân loại được vùng ID 80–177 trong lượt này | 0 bài Lv21–69 | 0 | Luồng phụ trách kết thúc không có báo cáo cuối; đồng thời toàn lượt đã dừng vì 429 | Chưa xác định được bài Lv21–69 nào từ chữ danh mục đã đọc; không suy là không tồn tại |
| Hệ thống được nêu tên | Chợ Thần Bí có trong bài 3479; Cấm Thuật và Bát Môn có trong bài 845 | 2 bài nguồn (3479 đọc toàn văn, 845 đọc toàn văn) | 0 | Shop Chuyên Biệt, Cổ Thần Chi Lộ, Bí Thuật, Thần Dụ, Tiên Nhân Bảo Cụ chưa tìm thấy bài chính thức đủ điều kiện trong lượt này | “Chưa tìm thấy” chỉ là trạng thái lượt quét bị chặn, không phải bằng chứng không có bài |

### Phân trang đã xác minh

- Danh mục Tin tức dùng phân trang phía máy chủ dạng `https://naruto.568play.vn/tin-tuc/<số trang>`, 10 bài/trang; liên kết trang cuối quan sát được là `/tin-tuc/107`.
- Các mốc đã chạm: `/tin-tuc/20` (31/12/2024–04/02/2025), `/tin-tuc/30` (17/11/2023–27/12/2023), `/tin-tuc/40` (08/09/2022–18/10/2022). Trang 50 và 60 nằm ngoài giai đoạn bản vá, chỉ dùng định vị.
- Chưa kiểm phân trang `/su-kien` và `/cam-nang` sau khi dừng vì 429; không giả định chúng dùng cùng mẫu.

### Inventory Tin tức/Sự kiện 12/2026

| ID bài | Ngày đăng | Loại | Trạng thái |
|---:|---|---|---|
| 3485 | 29/12/2026 | Bảo trì | Đã đọc toàn văn |
| 3483 | 26/12/2026 | Hoạt động 27/12/2026 | Đã đọc toàn văn |
| 3477 | 23/12/2026 | Khai mở máy chủ mới | Đã đọc toàn văn |
| 3481 | 22/12/2026 | Khuyến cáo kênh không chính thức | Đã đọc toàn văn |
| 3475 | 22/12/2026 | Khai mở máy chủ mới | Đã đọc toàn văn |
| 3479 | 21/12/2026 | Hoạt động 22/12/2026 | Đã đọc toàn văn |
| 3473 | 16/12/2026 | Hoạt động 17/12/2026 | Đọc dòng 0–455/484 |
| 3471 | 11/12/2026 | Hoạt động 12/12/2026 | Chưa đọc, 429 |
| 3469 | 08/12/2026 | Bảo trì | Đã đọc toàn văn |
| 3463 | 06/12/2026 | Hoạt động 07/12/2026 | Chưa đọc, 429 |
| 3465 | 03/12/2026 | Khai mở máy chủ mới | Đã đọc toàn văn |
| 3467 | 03/12/2026 | Khai mở máy chủ mới | Đã đọc toàn văn |
| 3461 | 01/12/2026 | Khai mở máy chủ mới | Đã đọc toàn văn |
| 3457 | 01/12/2026 | Hoạt động 02/12/2026 | Chưa đọc, 429 |
| 3459 | 01/12/2026 | Khai mở máy chủ mới | Đã đọc toàn văn |

URL đầy đủ của các bài không phải khai mở máy chủ nằm trong `source_url` của claims tương ứng; **ba bài** chưa đọc có URL dự kiến theo liên kết danh mục đã quan sát: `https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-12-12-2026-3471.html`, `https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-07-12-2026-3463.html` và `https://naruto.568play.vn/su-kien/noi-dung-hoat-dong-02-12-2026-3457.html`. Nội dung ba bài này chưa được dùng làm claim.

### URL ứng viên bản vá chưa đọc toàn văn

Các URL sau chỉ là ứng viên từ tìm kiếm/danh mục, chưa xác minh chứa bản vá thuộc sáu chủ đề; ngày trong slug không được dùng làm ngày đăng chính thức:

- https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-13-11-2022-2713.html
- http://naruto.568play.vn/su-kien/noi-dung-hoat-dong-28-11-2022-2721.html
- https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-23-12-2022-2733.html
- http://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-28-12-2022-2737.html
- http://naruto.568play.vn/su-kien/noi-dung-hoat-dong-29-09-2023-2861.html
- http://naruto.568play.vn/su-kien/noi-dung-hoat-dong-14-09-2023-652775615bf2b-2867.html (slug và ngày đăng trong kết quả tìm kiếm có khả năng lệch nhau; phải giữ cả hai khi kiểm chứng)
- http://naruto.568play.vn/su-kien/noi-dung-hoat-dong-28-11-2023-2889.html
- https://naruto.568play.vn/su-kien/noi-dung-hoat-dong-13-12-2023-2895.html
- http://naruto.568play.vn/su-kien/noi-dung-hoat-dong-01-02-2024-2919.html
- http://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-01-04-2024-2951.html
- https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-26-04-2024-2963.html
- http://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-31-05-2024-2981.html
- https://naruto.568play.vn/su-kien/noi-dung-hoat-dong-29-08-2024-3023.html
- http://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-23-09-2024-3035.html
- https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-27-11-2024-3065.html
- https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-17-12-2024-3075.html

## Phát hiện chính

| Chủ đề | Phát hiện từ chữ chính thức | Nguồn |
|---|---|---|
| Sau 3483/3485 | Bài mới nhất thấy trên trang chủ/danh mục là 3485 ngày 29/12/2026, chỉ ghi bảo trì/nâng cấp hệ thống; trong 11 bài đọc toàn văn và phần đã đọc của 3473 không thấy bản vá cân bằng, tướng mới hoặc thay đổi luật hệ thống | Bài 3485, 3483, 3479, 3473 |
| Chợ Thần Bí | 5 shop Ninja/Pet/trang bị/trang sức/đạo cụ; làm mới toàn bộ 100 Vàng hoặc miễn phí mỗi 6 giờ; làm mới shop chỉ định 50 Vàng; 100 Vàng tiêu = 1 tích điểm | Bài 3479, đăng 21/12/2026 (claim `-012`) |
| Cấm Thuật | Nguồn cũ 01/2016: 5 loại theo 5 thuộc tính; truyền thừa làm toàn bộ Cấm Thuật của người truyền biến mất, người nhận nhận một bộ phận thuộc tính | Bài 845, hiệu lực trong nội dung 13/01/2016, ngày đăng không hiển thị (claim `-015`, `-016`) |
| Bát Môn | Nguồn cũ 01/2016: mở ở cấp nhân vật 90; điều giáo Rock Lee 20 lần/ngày, mua thêm theo cấp VIP | Bài 845 |
| Sự kiện cuối 12/2026 | Nhiều hoạt động chạy 27–31/12/2026, nhưng Nạp Thẻ Trả Lễ kéo tới 25/01/2027; Cổ Vực Tầm Bảo tới 10/01/2027; Đặc Giá Mỗi Ngày tới 06/01/2027 | Bài 3483, 3479, 3473 |

Chi tiết từng khẳng định, trích gốc và câu hỏi client nằm trong `web-official-20261230.json` (**20 claims**, mọi claim `official_web_text`).

## Mâu thuẫn và điểm chưa rõ

1. **Vòng Quay:** bài 3473 đợt 17–21/12/2026 ghi “Vòng Quay Đặc Biệt”, trần nạp nhận lượt 5000 lần/ngày, lượt miễn phí/tiêu thuộc “Vòng Quay Vật Phẩm” (claim `-018`, có trích gốc riêng); bài 3483 đợt 27–31/12/2026 ghi “Vòng Quay Vàng”, trần 20 lần/ngày, lượt miễn phí/tiêu thuộc “Vòng Quay Lễ Kim” (claim `-006`). Mốc tiêu trên web cả hai bài đều 1000 Vàng/Lễ Kim. Giữ cả hai vế; chưa kết luận đổi luật hay khác vòng quay. Cần client xác nhận tên tab và trần thực tế.
2. **Nạp Thẻ Trả Lễ:** bài 3479 ghi 22–26/12/2026 (claim `-020`), bài 3483 ghi 27/12/2026–25/01/2027 (claim `-005`). Có thể là đợt mới nối tiếp; cần client xác nhận mốc có reset không.
3. **Nạp một lần:** “Nạp 1 Lần Trả Lễ” ghi mỗi mốc chỉ tham gia một lần, trong khi “Nạp thẻ 1 lần lễ thượng lễ” ghi lặp lại nạp có thể lặp lại nhận thưởng. Không gộp hai cơ chế.
4. **Cấm Thuật/Bát Môn:** nguồn chữ chắc chắn nhất đọc được trong lượt này là bài 845 hiệu lực 13/01/2016. Chưa đối chiếu được với bản vá 07/2022–01/2025 hay client hiện tại, nên không dùng làm luật hiện hành.
5. Nhiều mốc thưởng chỉ nằm trong ảnh bài viết; báo cáo không trích số từ ảnh.

## URL lỗi/bị chặn

- `https://naruto.568play.vn/tin-tuc/28` — HTTP 429; đây là lý do dừng toàn bộ lượt quét.
- `https://naruto.568play.vn/tim-kiem/C%E1%BA%A5m%20Thu%E1%BA%ADt` — HTTP 403.
- `https://naruto.568play.vn/tim-kiem/ng%E1%BB%8Dc` — HTTP 403.
- `https://naruto.568play.vn/tim-kiem/chuy%E1%BB%83n%20sinh` — HTTP 403.
- Không ghi nhận URL 404 trong phần đã chạm; các bài chưa đọc ở trên là chưa đọc vì 429, không phải 404.

## Remaining / điểm tiếp tục chính xác

Khi Coordinator cho phép chạy lại sau giới hạn 429:

1. Đọc dòng 456–484 của bài 3473; đọc toàn văn bài 3471, 3463, 3457; kiểm lại trang chủ/danh mục xem có bài đăng 30/12/2026 hoặc ID lớn hơn 3485 không.
2. Quét tiêu đề `/tin-tuc/42` → `/tin-tuc/21`, lọc bài đăng 01/07/2022–31/01/2025; kiểm `/su-kien` cùng khoảng để loại trùng và tìm bài chỉ nằm ở mục Sự kiện.
3. Mở toàn văn 16 URL ứng viên bản vá, tìm trong trang: `Update`, `chỉnh sửa`, `điều chỉnh`, `remake`, `Shop Ryo`, `Cấm Thuật`, `ngọc`, `tiềm năng`, `chuyển sinh`; chỉ lập claim sau khi đọc toàn văn.
4. Phân loại vùng bài ID 80–177 theo tiêu đề/danh mục trước, rồi đọc toàn văn bài cẩm nang Lv21–69 và bài hệ thống thuộc phạm vi; xác định riêng bài chính thức cho Shop Chuyên Biệt, Cổ Thần Chi Lộ, Bí Thuật, Thần Dụ, Tiên Nhân Bảo Cụ nếu có.
5. Đối chiếu Cấm Thuật/Bát Môn bài 845 với bản vá mới hơn và client; giữ cả hai vế nếu mâu thuẫn.
