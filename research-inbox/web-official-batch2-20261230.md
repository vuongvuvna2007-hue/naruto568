# Web chính thức batch 2 — quét bù 3471/3463/3457 và phần cuối 3473 (30/12/2026)

Worker `web-archaeologist`, đợt `D002-20261230-1700`. Không chạm client/tài khoản game. Mọi claim đều `source_type: "official_web_text"` kèm URL, ngày (hoặc `null` khi bản chữ không hiển thị ngày đăng) và trích gốc đủ đỡ mọi số/ngày/điều kiện trong claim. `accessed_at` là dấu thời gian theo lô của lượt quét bù, không phải giờ đọc từng bài. Giãn 2–3 giây/request tới `naruto.568play.vn`; **không gặp HTTP 429** trong phần quét bù này.

## Đã đọc

| Bài | URL | Trạng thái |
|---|---|---|
| 3471 | https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-12-12-2026-3471.html | Đọc toàn văn bản chữ (563 dòng) |
| 3463 | https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-07-12-2026-3463.html | Đọc dòng 0–447/507; phần cuối chưa trích claim |
| 3457 | https://naruto.568play.vn/su-kien/noi-dung-hoat-dong-02-12-2026-3457.html | Đọc dòng 0–461/535; phần cuối chưa trích claim |
| 3473 phần cuối | https://naruto.568play.vn/tin-tuc/noi-dung-hoat-dong-17-12-2026-3473.html | Đọc dòng 455–484 (phần còn thiếu của PR #3) |

Tổng **8 claim** trong `web-official-batch2-20261230.json`.

## Điểm đáng chú ý / mâu thuẫn chữ gốc

- Vòng Quay bài 3463 cùng tên/trần với bài 3473 (Đặc Biệt, trần nạp 5000/ngày, miễn phí Vật Phẩm, tiêu 1000 thêm lượt Vật Phẩm tối đa 20/ngày), khác bài 3483 (Vàng/Lễ Kim, trần 20/ngày) — xem claim batch2-003 và PR #3 claim `-006`/`-018`.
- Nhiều mục trong bài 3463 ghi thời gian bắt đầu `07/11/2026` trong khi đầu bài là hoạt động 07/12/2026; cuối bài 3471 và 3457 có mục ghi `07/11/2026–11/11/2026` lệch đợt chính. Giữ nguyên chữ gốc trong `conflicts`, không tự sửa tháng, không dùng các mốc tháng 11 đó làm mốc hiệu lực chắc chắn.
- Đập Trứng bài 3463 cùng các số 1 búa miễn phí/ngày, 300 Vàng/búa, 9 trứng, làm mới 200 Vàng, Đập nhiều 2400 Vàng như bài 3473/3483; chữ web vẫn không ghi Kẹo/Huy Chương bảo lưu hay xóa sau đợt.

## Remaining (chưa làm trong batch 2 này)

1. Quét tiêu đề `/tin-tuc/42` → `/tin-tuc/21` (bản vá 07/2022–01/2025) và mở toàn văn 16 URL ứng viên của PR #3 — chưa làm, tránh dồn request sau khi đã đọc 3 bài dài.
2. Phân loại vùng bài ID 80–177 và cẩm nang Lv 21–69 — chưa làm.
3. Phần cuối bài 3463 (dòng 448–507) và 3457 (dòng 462–535) chưa trích claim riêng.
4. Đối chiếu client cho Vòng Quay/Đập Trứng vẫn thuộc `client-auditor`.

Repo công khai: không dữ liệu cá nhân/token/ảnh client trong báo cáo này.
