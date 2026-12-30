# Web chính thức batch 3 — danh mục 42→21, 16 URL ứng viên, vùng bài cũ, cẩm nang, phần cuối 3463/3457 (30/12/2026)

Worker `web-archaeologist`, đợt `D004-20261230-1820`. Không chạm client/tài khoản game, không đăng nhập. Mọi claim đều `source_type: "official_web_text"`, một vế/claim, kèm URL và trích gốc đủ đỡ mọi số/ngày/điều kiện trong claim; `published_at: null` khi bản chữ đã đọc không hiển thị ngày đăng (không dùng ngày trong slug). `accessed_at` là dấu thời gian theo lô của lượt quét batch 3, không phải giờ đọc từng bài. Giãn 2–3 giây/request tới `naruto.568play.vn`; **không gặp HTTP 429** trong toàn bộ lượt quét này.

Tổng **13 claim** trong `web-official-batch3-20261230.json`.

## 1. Quét tiêu đề `/tin-tuc/42` → `/tin-tuc/21`

22 trang, 10 bài/trang = **220 bài**. Trang 42: 16/06/2022–25/07/2022; trang 41: 30/07/2022–03/09/2022 (cả hai chủ yếu "Nội dung hoạt động" + khai mở máy chủ, chỉ đếm máy chủ, không chép tên). Trang 40→21 (200 bài): **166** "Nội dung hoạt động", **22** khai mở máy chủ, **12** loại khác:

| Trang | Khoảng ngày đăng hiển thị | Loại khác (nguyên văn) |
|---|---|---|
| 40 | 18-10-2022 – 08-09-2022 | "Event Đặc Biệt Mừng Ngày Phụ Nữ Việt Nam" 18-10-2022; "Event Đặc Biệt: Tết Trung Thu 09/09/2022" 08-09-2022 |
| 39 | 27-11-2022 – 20-10-2022 | — |
| 38 | 06-01-2023 – 02-12-2022 | "Chúc Mừng Năm Mới 2023" 31-12-2022; "Even Đặc Biệt Chúc Mừng Năm Mới 28/12/2022" 27-12-2022 |
| 37 | 10-02-2023 – 11-01-2023 | "Chúc Mừng Năm Mới Quý Mão" 22-01-2023 |
| 36 | 27-03-2023 – 15-02-2023 | — |
| 35 | 16-05-2023 – 01-04-2023 | — |
| 34 | 05-07-2023 – 21-05-2023 | — |
| 33 | không hiển thị ngày đăng; ngày trong tiêu đề 15/08/2023 – 11/07/2023 | "Bảo Trì Máy Chủ" ×2 (không hiển thị ngày đăng) |
| 32 | 03-10-2023 – 19-08-2023 | — |
| 31 | 17-11-2023 – 08-10-2023 | — |
| 30 | 27-12-2023 – 17-11-2023 | — |
| 29 | 05-02-2024 – 01-01-2024 | "Sự kiện Vòng Quay Như Ý" 05-02-2024; "Bảo Trì Máy Chủ 31-01-2024" 31-01-2024 |
| 28 | 11-03-2024 – 05-02-2024 | "Chúc Mừng Năm Mới Giáp Thìn 2024" 09-02-2024 |
| 27 | 20-04-2024 – 15-03-2024 | — |
| 26 | không hiển thị ngày đăng; ngày trong tiêu đề 31/05/2024 – 26/04/2024 | "[Thông Báo] Bảo Trì Máy Chủ" (không hiển thị ngày đăng) |
| 25 | 14-07-2024 – 04-06-2024 | — |
| 24 | 23-08-2024 – 19-07-2024 | — |
| 23 | 07-10-2024 – 28-08-2024 | — |
| 22 | 16-11-2024 – 12-10-2024 | — |
| 21 | 26-12-2024 – 21-11-2024 | "[Thông báo] Dịch Vụ Thanh Toán Trên 568play" 25-12-2024 |

Kết luận giới hạn ở tiêu đề: trong 220 tiêu đề **không thấy tiêu đề bản vá/cập nhật hệ thống** (ngọc, chuyển sinh, tiềm năng, Shop Ryo, Cấm Thuật, cân bằng tướng); loại khác chỉ là event đặc biệt, chúc mừng năm mới, bảo trì và thông báo thanh toán. Đây là kết quả quét tiêu đề, không phải bằng chứng nội dung từng bài hoạt động không chứa thay đổi hệ thống (xem mục 2 với 16 bài đã mở toàn văn).

## 2. Mở toàn văn 16 URL ứng viên của PR #3

Cả 16 URL mở được, không 429. Tìm trong từng trang: `Update`, `chỉnh sửa`, `điều chỉnh`, `remake`, `Shop Ryo`, `Cấm Thuật`, `ngọc`, `tiềm năng`, `chuyển sinh`, `cân bằng`.

| ID | Mục | Dòng | Ngày hoạt động đầu bài | Từ khóa có xuất hiện |
|---|---|---:|---|---|
| 2713 | tin-tuc | 594 | 13/11/2022–17/11/2022 (Dung Luyện tới 30/11/2022) | không thấy từ khóa |
| 2721 | su-kien | 517 | 28/11/2022–02/12/2022 | không thấy từ khóa |
| 2733 | tin-tuc | 522 | 23/12/2022–06/01/2023 | không thấy từ khóa |
| 2737 | tin-tuc | 467 | 28/12/2022–02/01/2023 | không thấy từ khóa |
| 2861 | su-kien | 417 | 29/09/2023–03/10/2023 | `Update` (Xổ Số, claim -010) |
| 2867 | su-kien | 497 | đăng 13-10-2023; 14/10/2023–18/10/2023 | `Update` (Xổ Số) |
| 2889 | su-kien | 453 | 28/11/2023–02/12/2023 | `Update` (Xổ Số) |
| 2895 | su-kien | 517 | 13/12/2023–27/12/2023 | không thấy từ khóa |
| 2919 | su-kien | 539 | 01/02/2024–05/02/2024 | không thấy từ khóa |
| 2951 | tin-tuc | 553 | 01/04/2024–15/04/2024 | không thấy từ khóa |
| 2963 | tin-tuc | 513 | đăng 25-04-2024; 26/04/2024–30/04/2024 | `Update` (Xổ Số) |
| 2981 | tin-tuc | 507 | 31/05/2024–04/06/2024 | `Update` (Xổ Số) |
| 3023 | su-kien | 501 | 29/08/2024–07/09/2024 | không thấy từ khóa |
| 3035 | tin-tuc | 493 | 23/09/2024–02/10/2024 | `Update` (Xổ Số) |
| 3065 | tin-tuc | 579 | 27/11/2024–01/12/2024 | không thấy từ khóa |
| 3075 | tin-tuc | 690 | 17/12/2024–31/12/2024 | `remake` (tên Ninja, claim -011) |

- Không bài nào trong 16 bài là bản vá/update hệ thống thật: `Update` chỉ là "update số liệu mở thưởng" của Xổ Số (6 bài, cùng một câu), `remake` chỉ nằm trong tên Ninja bài 3075. Các từ khóa còn lại không xuất hiện ở cả 16 bài.
- URL 2867 ghi `14-09-2023` trong slug nhưng nội dung ghi ngày đăng 13-10-2023 và hoạt động 14/10/2023–18/10/2023 — giữ cả hai, không dùng slug làm ngày đăng.
- **Giao tập với phần đã làm:** 9/16 ứng viên thuộc mục tin-tuc (2713, 2733, 2737, 2951, 2963, 2981, 3035, 3065, 3075) nằm trong khoảng ngày của quét danh mục 42→21 ở mục 1; 7/16 thuộc mục su-kien (2721, 2861, 2867, 2889, 2895, 2919, 3023) không nằm trong quét danh mục tin-tuc đó. Danh mục không hiển thị ID bài nên không đối chiếu được từng ID với từng dòng danh mục, chỉ đối chiếu theo mục + khoảng ngày. Không ứng viên nào trùng bài đã có claim ở PR #3 (bài 845, 3469, 3473, 3479, 3481, 3483, 3485) hay PR #13 (3457, 3463, 3471, 3473) — không trùng claim.
- Claim rút từ nhóm này: Đập Trứng giá 2022 và Dung Luyện (2713), Xổ Số (2861), remake tên Ninja (3075).

## 3. Vùng bài ID 80–177 và cẩm nang Lv 21–69

- Danh mục **không hiển thị ID bài**, nên không gán được ID 80–177 cho từng tiêu đề và không suy ID từ vị trí trang. Thay vào đó đã quét tiêu đề vùng cũ nhất của mục tin-tuc: trang 107 (2 bài, 21-12-2015 và 22-12-2015) và trang 106→97 (100 bài, 25-12-2015–26-10-2018): hoạt động/sự kiện 23, khai mở máy chủ 39 (chỉ đếm), bảo trì 18, hướng dẫn 7, khác 13.
- Trong 100 tiêu đề trang 106→97 **không có bài cẩm nang Lv 21–69**: không tiêu đề nào chứa "Cẩm nang", "Lv" hay mốc cấp độ. Cả 7 bài "hướng dẫn" là hướng dẫn nạp thẻ/mua thẻ hoặc hướng dẫn hoạt động theo mùa (2017–2018). Hai tiêu đề đáng chú ý vùng cũ: "Hé lộ siêu update tháng 1 "Bát Môn Độn Giáp"" 12-01-2016 (trang 106, cùng chủ đề bài 845 đã có claim ở PR #3) và "Nội Dung Update Phiên Bản Đặc Biệt Tháng 10/2018" 01-10-2018 (trang 98) — mới ghi tiêu đề, chưa mở toàn văn trong batch này (xem Remaining).
- Danh mục `/cam-nang` chỉ hiển thị **2 bài**, đều ngày 30-10-2018: "[Cẩm Nang] Đặc Điểm Hệ Phái" và "[Cẩm Nang] Kinh Nghiệm Tân Thủ" (claim -012, -013). Bài Kinh Nghiệm Tân Thủ mở được nhưng bản chữ không có nội dung thân bài (chỉ tiêu đề + ngày đăng), nên không rút claim nội dung và không xác định được bài Lv 21–69 nào từ danh mục này. Không suy là bài Lv 21–69 không tồn tại ngoài các danh mục đã đọc.

## 4. Phần cuối 3463 / 3457

- 3463 dòng 440–507/507: Nạp thẻ 1 lần lễ thượng lễ, Đạo cụ cao cấp tích nạp tặng (cả hai ghi 07/11/2026–11/11/2026, lệch đợt chính 07/12/2026 — giữ nguyên chữ gốc) và Túi Tiền Thanh Oa "Nhật Tiến Đấu Kim" (07/11/2026–11/12/2026). Claim -001, -002, -003.
- 3457 dòng 455–535/535: quy tắc Nạp thẻ 1 lần, Đạo cụ cao cấp tích nạp tặng (07/11/2026–11/11/2026, lệch đợt chính 02/12/2026) và Báo Danh (02/12/2026–21/12/2026, gồm quỹ giá trị tiêu 2000 Vàng). Claim -004, -005, -006, -007. Phần liên kết "Sự Kiện liên quan" cuối bài không dùng làm claim (có tên máy chủ, đã lược khỏi báo cáo).

## Remaining (chưa làm / chưa xác minh)

1. Mở toàn văn 2 bài update vùng cũ mới thấy tiêu đề: "Hé lộ siêu update tháng 1 "Bát Môn Độn Giáp"" (12-01-2016) và "Nội Dung Update Phiên Bản Đặc Biệt Tháng 10/2018" (01-10-2018); đối chiếu với bài 845 của PR #3.
2. ID bài 80–177 vẫn chưa gán được theo từng bài vì danh mục không hiển thị ID; cần cách đối chiếu khác (mở từng liên kết vùng cũ nhất) nếu Coordinator muốn bảng ID chính xác.
3. Bài "[Cẩm Nang] Kinh Nghiệm Tân Thủ" thân bài trống trong bản chữ đã đọc; cẩm nang Lv 21–69 chưa tìm thấy trong danh mục Cẩm Nang, vùng tin-tuc cũ nhất và tìm kiếm web — chưa kết luận không tồn tại.
4. Quét tiêu đề mục `/su-kien` cùng khoảng 07/2022–01/2025 để loại trùng với tin-tuc và tìm bài chỉ nằm ở mục Sự kiện (batch này mới mở 7 bài su-kien ứng viên).
5. Đối chiếu client cho các claim batch 3 vẫn thuộc `client-auditor`; đặc biệt giá Đập Trứng 2022 (claim -008) so với đợt 12/2026 và mốc tháng 11 lệch đợt ở 3463/3457.

Repo công khai: không dữ liệu cá nhân, tên máy chủ/người chơi, token hay ảnh client trong báo cáo này.
