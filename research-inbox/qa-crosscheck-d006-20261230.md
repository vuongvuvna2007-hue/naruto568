# QA cross-check D006 — phản biện đối kháng PR #20 (M06 bổ sung) và PR #21 (web-official batch 4) (30/12/2026)

Worker `qa-verifier`, đợt `D006-20261230-1900`. Không chạm client game, không đăng nhập game, không chạy mã lấy từ repo/PR (kiểm tra tương đương `tools/muse.py check` bằng script tự viết trên nội dung JSON tải về; `tools/muse.py` trên `main` chỉ đọc text). Không mở lại hàng loạt trang `naruto.568play.vn` trong lượt QA này.

## Phạm vi và mốc kiểm

- Xác minh lại độc lập: commit mới nhất sửa `DISPATCH.md` trên `main` là `921b937ec19251de3c325dd12e99343c9a0e3e69`, author/committer `vuongnguyen16` (thuộc danh sách tin cậy), `campaign_status: ACTIVE`, `dispatch_id: D006-20261230-1900`.
- Đã đọc trên `main`: `AGENTS.md`, `DISPATCH.md`, `QUEUE.md`, `research-inbox/README.md`, `tools/muse.py` (text), `reviews/M06-20261230-182218.json` (`again`, duyệt 7/13 dòng), `reviews/M07-20261230-183201.json` (`again`, duyệt 16/17 dòng), cùng báo cáo gốc M06/M07 để đối chiếu.
- PR mở lúc bắt đầu QA (khoảng 19:26 30/12/2026 Asia/Saigon): chỉ PR #20 và PR #21. Phạm vi QA là các PR D006 đã mở tại thời điểm kiểm cuối trước khi nộp báo cáo này; PR client xuất hiện sau mốc đó (M07 bổ sung/M08+) chưa được QA trong báo cáo này.

## PR #20 — `[Muse] M06-20261230-190700` (nhánh `muse/M06-20261230-190700`)

**Verdict: ĐẠT phần lõi được giao (số lượng Kukuo-Han + tìm thấy Gai Cực Hạn), CẦN SỬA/LÀM RÕ NHẸ 3 điểm dưới đây trước khi reviewer duyệt tên nguyên liệu ô 1.** Không phát hiện rò rỉ quyền riêng tư.

### Kiểm cấu trúc (script tự viết tương đương `muse.py check`)

- Đúng 1 tệp mới `reports/M06-20261230-190700.json` (24 dòng thêm, 5.262 byte, dưới trần 64 KiB), không sửa tệp nào khác; base `main` = `921b937…`.
- Trường gốc đúng mẫu `run/read_only/privacy_checked/observations/remaining`; `read_only` và `privacy_checked` đều `true`; không trùng khóa JSON.
- 12 quan sát (trần 40), 0 `blocked`, 3 mục `remaining`; mọi dòng đủ 6 trường `feature/at/path/kind/quote/finding`, `feature` đều `F065` (đúng phạm vi M06 trong `QUEUE.md`), `kind` đều `seen`, quote không rỗng, không chứa chuỗi chưa tải (`tttt`, `x/9999`).
- Mốc giờ 19:07:49–19:12:55 (+07:00) nằm trong cửa sổ 45 phút kể từ giờ run 19:07:00; độ dài `path`/`quote`/`finding` trong giới hạn của `muse.py`.
- Kết quả script tự viết: `OK 12 rows, 0 blocked`.

### Đối chiếu yêu cầu `again` của M06 (review 182218)

- 4 nguyên liệu Kukuo-Han đã có số lượng trên ô ngay trong `quote` (dòng 1–4): **1 / 500 / 700 / 90** — khớp đúng 4 số mà review trước loại vì chưa đưa vào quote. Đây là số lượng yêu cầu của công thức hiển thị trên ô, đúng thứ DISPATCH yêu cầu chép; không phải tử số bộ đếm cá nhân.
- Gai Cực Hạn đã tìm thấy trong danh mục Ninja SSS (dòng 5), kèm 4 nguyên liệu có số lượng trên ô (dòng 6–9): **3 / 700 / 900 / 300**. Đã kiểm kê thêm Ninja SS+ Đặc Biệt (dòng 10, 4 đầu ra — khớp số 4 mục trong báo cáo M06 trước) và Ninja SS (dòng 11, 6 đầu ra), cả hai không có Gai Cực Hạn; `remaining` ghi đã cuộn cả ba danh mục tới cuối.
- `finding` khớp `quote`, không suy diễn vượt bằng chứng: các finding dòng 1–9 chỉ khẳng định thứ tự ô + có số lượng; dòng 10–11 khẳng định vắng mặt dựa trên kiểm kê toàn danh mục (bằng chứng đầy đủ nằm ở `path`/`remaining`, quote chỉ liệt kê tên đã đọc — reviewer nên hiểu đây là khẳng định kiểm kê, không phải quote tự chứng minh).
- Trung thực về phần chưa đọc: `remaining` thừa nhận một đầu ra Ninja SSS giữa Kabuto Snake Sage và Hinata-The Last chưa đọc được tên (tooltip bị cắt) — vì vậy kiểm kê Ninja SSS dòng 12 (6 tên) **chưa phải toàn bộ danh mục**; báo cáo không tuyên bố ngược lại.

### Quyền riêng tư

- Không có tử số/mẫu số bộ đếm cá nhân (không mẫu `x/y` nào trong quote), không nickname, không tên/mã máy chủ cá nhân, không email, không token/cookie, không ảnh, không URL phiên. Quét mẫu rủi ro tương đương `RISK` của `muse.py` trên mọi trường: sạch.

### Điểm cần sửa/làm rõ (nhẹ, không chặn phần số lượng)

1. **Quote dòng 1 và 6 trộn tên đầu ra với nguyên liệu ô 1.** Quote ghi `Kukuo-Han | Cấp dùng: 1 | Rương chọn tướng SS+ Huyền Thoại | số lượng trên ô: 1` (và tương tự `Gai Cực Hạn … số lượng trên ô: 3`), trong khi báo cáo M06 trước (dòng 7) ghi nguyên liệu ô 1 là "Rương chọn tướng SS+ Huyền Thoại". `remaining` thừa nhận tên nguyên liệu ô 1 đọc từ tooltip bị cắt mép trên. Rủi ro: khâu tích hợp kiến thức đọc quote này có thể ghi sai tên nguyên liệu ô 1 thành Kukuo-Han/Gai Cực Hạn. Đề nghị worker sửa quote dòng 1/6 để tách rõ đâu là tên đầu ra, đâu là tên nguyên liệu (hoặc ghi `[không đọc rõ]` cho phần bị cắt), giữ nguyên số lượng 1 và 3. Finding hiện tại không nêu tên nguyên liệu nên chưa có khẳng định sai, nhưng quote chưa đủ sạch để duyệt tên nguyên liệu ô 1.
2. **Tên nguyên liệu ô 4 lệch với báo cáo trước:** PR #20 ghi "Rương Chakra Bậc Cao Ngẫu Nhiên", báo cáo M06 trước dòng 10 ghi "Rương Chakra Bậc Cao" (mô tả bị cắt mép phải). Cần xác nhận tên đầy đủ đúng là có "Ngẫu Nhiên" hay không khi có phiên client; tới lúc đó không nên chốt tên này vào kiến thức như đã xác minh hai nguồn.
3. **Mô tả PR ghi "M06 bổ sung theo D005"** — đợt hiện tại là D006; nên sửa mô tả PR cho khớp `dispatch_id`. Ngoài ra báo cáo JSON không ghi dòng môi trường quan sát (Basilisk + Flash NPAPI) như các báo cáo trước; không phải lỗi theo `muse.py`, nhưng reviewer không kiểm chứng được môi trường từ chính tệp báo cáo.

## PR #21 — `[Research] Web official batch 4 20261230` (nhánh `research/web-official-batch4-20261230`)

**Verdict: ĐẠT, kèm 1 lưu ý diễn đạt về trùng lặp mảnh claim với PR #3.** Remaining trung thực; không trộn nhãn nguồn; không rò rỉ quyền riêng tư.

### Kiểm cấu trúc và nhãn nguồn

- Đúng 2 tệp mới trong `research-inbox/`: `web-official-batch4-20261230.md` (73 dòng) và `.json` (162 dòng, mảng 10 claim), không sửa tệp nào khác; base `main` = `921b937…`.
- Cả 10 claim đều `source_type: "official_web_text"`, đủ trường như batch 3 (`id/topic/claim/quote/source_url/published_at/accessed_at/accessed_at_note/effective_date/conflicts/client_check_question`), URL đều thuộc `naruto.568play.vn`, ngày đăng khớp quote (843: 12-01-2016; 1565: 01-10-2018; 2829: 17-07-2023), trích gốc ngắn đỡ được số/ngày/tên trong claim. `accessed_at` là dấu theo lô và đã khai rõ không phải giờ đọc từng bài.
- Không claim nào rút số từ ảnh: bảng trong ảnh bài 1565 không được phiên âm và không gán nhãn `official_web_image`; phần "sắp xuất hiện" cuối bài 1565 (huyết kế giới hạn mới, Tướng Chiriku) không bị rút thành claim hiệu lực 04/10/2018. Chữ gốc lạ ("hiệu giả") được giữ nguyên, không tự sửa.
- Claim -010 chứa vế phủ định "không nêu chi tiết bản vá/hệ thống cụ thể" — quote một mình không chứng minh được sự vắng mặt; vế này dựa trên việc mở toàn văn đã khai trong tệp `.md`. Chấp nhận được vì đã khai phương pháp, nhưng reviewer nên coi đây là kết quả đọc toàn văn của worker, không phải bằng chứng quote.

### Đối chiếu batch 3 / PR #17 remaining

- Remaining 1 của batch 3 (mở toàn văn 2 bài 843 và 1565, đối chiếu bài 845 của PR #3): **đã làm**. Remaining 4 (quét tiêu đề `/su-kien` 07/2022–01/2025): **đã làm** (xem dưới). Remaining 2, 3, 5 của batch 3 (gán ID 80–177, cẩm nang Lv 21–69, đối chiếu client) không thuộc phạm vi batch 4 và batch 4 không tuyên bố đã xong các mục đó.
- **Lưu ý trùng lặp mảnh:** tệp `.md` nói batch này "chỉ rút phần chưa có claim" của bài 843, nhưng claim -001 lặp mốc cập nhật 15h 13/01/2016 đã có ở claim `web-official-20261230-015` (PR #3, bài 845) và claim -003 lặp mảnh "thu thập tinh khí, kích hoạt điểm thiên phú" đã có ở claim `-017`. Phần mới thật sự là: bài hé lộ 843 cùng đợt, tu luyện chỉ định Ninja/học tối đa một bậc (claim -002), thiên phú mới sau khi tu luyện tối đa một cửa (phần sau của -003) và gấp đôi thưởng điều giáo (-004). Trường `conflicts` của từng claim đã khai việc cùng đợt/không lặp chi tiết, nên đây là lỗi diễn đạt ở câu tóm tắt trong `.md`, không phải claim sai; đề nghị sửa câu đó thành "chủ yếu rút phần chưa có claim, trừ mốc đợt và mảnh tinh khí đã có ở PR #3".

### Nhất quán số liệu quét `/su-kien` trang 17–37

- Cộng lại từ bảng theo trang: 3 (trang 17) + 19×10 (trang 18–36) + 4 (trang 37) = **197 tiêu đề** trong giai đoạn 01-07-2022–31-01-2025, khớp tổng đã khai; 21 trang × 10 = 210 tiêu đề đã mở, 13 tiêu đề ở hai trang biên nằm ngoài giai đoạn.
- Phân loại cộng lại: "Nội dung hoạt động" theo từng trang cộng đúng **186**; 11 tiêu đề còn lại liệt kê nguyên văn kèm URL = 3 bảo trì + 8 khác, khớp tổng 186/3/8/0 khai mở máy chủ. Lưu ý phân loại theo **tiêu đề nguyên văn**: hai bài slug `noi-dung-hoat-dong-…` nhưng tiêu đề "Even/Event Đặc Biệt…" được xếp "Khác" — nhất quán với cách liệt kê, reviewer không nên hiểu 186 là số bài hoạt động theo nội dung.
- Khoảng ngày từng trang nối nhau không chồng lấn bất thường và chứa đúng các tiêu đề không-phải-hoạt-động đã liệt kê (ví dụ trang 29 chứa 2 bài bảo trì tháng 07/2023; trang 33 chứa 3 bài chúc mừng cuối 2022/đầu 2023).
- Đối chiếu chéo với quét `/tin-tuc` của batch 3: 10/11 tiêu đề không-phải-hoạt-động của batch 4 cũng xuất hiện trong danh sách "loại khác" của batch 3; tiêu đề còn lại (Chúc Mừng Năm Mới Ất Tỵ, 27-01-2025) nằm ngoài khoảng quét tin-tuc của batch 3. Ngược lại, bài bảo trì không hiển thị ngày đăng ở trang tin-tuc 26 và thông báo thanh toán 25-12-2024 của batch 3 không xuất hiện trong quét `/su-kien` — hai mục không trùng nhau hoàn toàn, đúng lý do phải quét riêng `/su-kien`. Không thấy mâu thuẫn số liệu giữa hai batch.
- Kết luận "không thấy tiêu đề bản vá/cập nhật hệ thống" được giới hạn đúng ở mức tiêu đề; batch 4 không tuyên bố đã loại trừ thay đổi hệ thống ẩn trong thân 186 bài hoạt động.

### Remaining và quyền riêng tư

- Remaining trung thực: (1) bảng chi tiết trong ảnh bài 1565 chưa phiên âm — liệt kê cụ thể từng bảng, cần worker `official_web_image` riêng nếu muốn số; (2) thân 186 bài "Nội dung hoạt động" chưa mở toàn văn trong batch này (trừ ứng viên batch 3 đã mở); (3) đối chiếu client vẫn thuộc `client-auditor`. Cả ba đều khớp nội dung đã nộp, không hứa quá.
- Không nickname, tên máy chủ cá nhân (chỉ có cụm chung "toàn bộ máy chủ", "Event Server Mới"), email, token hay ảnh client trong cả hai tệp.

## Đối chiếu chéo 4 tầng nguồn

- `client_seen` (PR #20, F065): số lượng công thức Kukuo-Han/Gai Cực Hạn chỉ có ở tầng client; batch 4 không có claim web nào về hai công thức này nên không có xác nhận chéo — không được diễn đạt thành "web xác nhận công thức".
- `official_web_text` (PR #21): Cấm Thuật/Bát Môn Độn Giáp (2016), shop/Ngọc Tứ Linh 15 sao/Lv 39 (2018) và bảo trì "nâng cấp hệ thống" (2023) đều là văn bản chính thức theo thời điểm đăng, **chưa đối chiếu client**; `client_check_question` của từng claim đã đặt đúng câu hỏi còn thiếu.
- Không trộn loại ngọc: Ngọc Tứ Linh tăng sao 11–15 (`official_web_text`, bài 1565) khác Ngọc Né tránh/đỡ đòn cấp 13–17 (`client_seen`, M07) — không suy bảng này từ bảng kia; Ngọc đỡ đòn 13–17 vẫn còn thiếu chờ M07 bổ sung.
- `official_web_image`: không có claim nào trong hai PR; số trong ảnh bài 1565 vẫn là khoảng trống đã khai, không được lấp bằng suy đoán.
- `community_unverified_on_client`: không xuất hiện trong hai PR D006 này; không có khẳng định cộng đồng nào bị nâng nhãn thành chính thức hay client.
- Không phát hiện mâu thuẫn trực tiếp giữa hai PR; điểm lệch duy nhất cần theo dõi là tên nguyên liệu ô 4 của F065 giữa hai báo cáo client (mục PR #20 điểm 2) — cả hai đều `client_seen` nhưng đọc ở hai lượt khác nhau, một lượt bị cắt mép.

## Tổng kết QA D006

| PR | Verdict | Việc còn lại |
|---|---|---|
| #20 M06-20261230-190700 | Đạt phần lõi; cần sửa/làm rõ nhẹ | Tách tên đầu ra khỏi tên nguyên liệu ô 1 ở quote dòng 1/6 (giữ số lượng 1 và 3); xác nhận tên đầy đủ nguyên liệu ô 4; sửa mô tả PR D005 → D006 |
| #21 web-official batch 4 | Đạt | Sửa câu tóm tắt trùng lặp mảnh claim với PR #3 trong tệp `.md` (không ảnh hưởng claim) |

Phần chưa QA được trong báo cáo này: mọi PR client xuất hiện sau thời điểm kiểm cuối (M07 bổ sung Ngọc đỡ đòn 13–17 + tab Tiến hóa/Tăng sao, M08/M09/M10) — cần lượt QA riêng khi các PR đó mở. Báo cáo này không tự merge và không sửa `main`.
