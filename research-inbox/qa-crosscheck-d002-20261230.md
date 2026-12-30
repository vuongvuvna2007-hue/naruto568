# QA đối kháng Swarm — D002-20261230-1700 (30/12/2026)

Worker: `qa-verifier`. Không chạm client/tài khoản game, không đăng nhập game, không sửa nhánh worker, không tự merge.

## Phạm vi, SHA và thời điểm cắt dữ liệu

- Author `DISPATCH.md` đã xác minh thuộc danh sách tin cậy (`vuongnguyen16`); QA kiểm lại qua API: commit mới nhất sửa `DISPATCH.md` trên `main` tại thời điểm rà là `e0e54a7a78ced32372bc51f6312ac80a1fd033c0`, author/committer `vuongnguyen16`. Lưu ý `main` đã tiến lên `dispatch_id: D005-20261230-1838` trong lúc QA chạy; báo cáo này vẫn là QA của đợt `D002-20261230-1700` theo phân công gốc, và ghi nhận thêm các PR xuất hiện sau đó trong phạm vi được giao kiểm lại.
- Đã đọc (chỉ đọc text, không chạy code/git trong bản clone): `DISPATCH.md`, `AGENTS.md`, `QUEUE.md`, `research-inbox/README.md`, `research-inbox/qa-crosscheck-20261230.md` (toàn bộ lỗi D001), `tools/muse.py` (để mô phỏng quy tắc kiểm). Nội dung PR lấy qua GitHub connector API (`list_pull_requests`, `pull_request_read` get_files, `get_file_contents` theo ref, `list_commits`).
- Trạng thái thật tại thời điểm cắt (khoảng 18:47 giờ Việt Nam, 30/12/2026) — nhiều PR đã được người duyệt merge song song, không còn ở trạng thái lúc giao việc:

| PR | Nhánh | Head | Trạng thái | Nội dung đã rà |
|---|---|---|---|---|
| #3 web-official | `research/web-official-20261230` | `338b9e7` | đã merge | 2 tệp, 20 claim `official_web_text` |
| #4 community-mechanics | `research/community-mechanics-20261230` | `b04402e` | đã merge | 2 tệp, 9 claim `community_unverified_on_client` |
| #8 M03 | `muse/M03-20261230-165439` | `39bb26f` | đã merge | 1 tệp, 18 dòng |
| #9 M02 bổ sung | `muse/M02-20261230-170754` | `e5d7459` | đã merge | 1 tệp, 9 dòng |
| #10 M04 (bản 1) | `muse/M04-20261230-171428` | `c72748f` | đã merge | 1 tệp, 11 dòng |
| #11 M04 (bản 2) | `muse/M04-20261230-171747` | `6581af6` | đã merge | 1 tệp, 25 dòng |
| #12 images-meta + bảng ảnh | `research/images-meta-and-events-20261230` | `efa0840` | đã merge | 3 tệp: metadata 2085/2091, bảng ảnh 3483 (28 ảnh/197 dòng), 3313 (33 ảnh/231 dòng) |
| #13 web batch2 | `research/web-official-batch2-20261230` | `f26232b` | đã merge | 2 tệp, 8 claim `official_web_text` |
| #14 M05 | `muse/M05-20261230-181642` | `d129a73` | đã merge | 1 tệp, 12 dòng |
| #15 M06 | `muse/M06-20261230-182218` | `bb142a7` | đã merge | 1 tệp, 13 dòng |
| #17 web batch3 | `research/web-official-batch3-20261230` | `8e444ca` | **còn mở** (ngoài phân công gốc D002, chỉ ghi nhận) | 2 tệp, 13 claim `official_web_text` |
| #18 M07 | `muse/M07-20261230-183201` | `2bd0a77` | **còn mở** | 1 tệp, 17 dòng |

- M08 chưa có PR tại thời điểm cắt (phiên Basilisk mất khoảng 18:43, VM restart theo bối cảnh giao việc) — QA không có gì để kiểm cho M08.
- Giới hạn QA: kiểm cấu trúc, khớp claim/finding↔quote, mẫu số, nhãn nguồn, quyền riêng tư và đối chiếu chéo trên chính diff/PR body/tên nhánh. QA **không** mở lại từng URL nguồn chính thức/cộng đồng và không mở lại từng ảnh gốc, nên tính đúng của việc chép số từ trang/ảnh chưa được xác minh độc lập tại nguồn. Client reports kiểm bằng script Python của chính QA mô phỏng quy tắc trong `tools/muse.py`; **không chạy trực tiếp `tools/muse.py` từ bản clone** (execution-risk).

## 1. Kiểm lại từng lỗi Cao/Trung D001 trên PR #3/#4 (và các lỗi D001 liên quan đã được D002 xử lý)

### Cao D001

| Lỗi D001 | Kết luận | Bằng chứng |
|---|---|---|
| Cao #1 — PR #3 quote không đỡ claim nhiều vế | **Đạt** | 20/20 claim: mọi số/ngày/điều kiện/phủ định trong `claim` đều nằm trong `quote` kèm theo (QA kiểm máy từng claim; số duy nhất không nằm trong quote là ID bài như 3483/3473, vốn nằm trong `source_url`). Ví dụ đã sửa đúng các mẫu bị nêu: `-005` quote chứa 50% + 27/12/2026–25/01/2027 + không tính điểm VIP; `-006` quote chứa 500/20/1 miễn phí/1000/20; `-007` chỉ còn đợt 3483 với đủ 1 búa miễn phí, 300, 9, 200, 2400; `-009` 900%, `-011` 2000/20 lần, `-012` 100/50/100=1/không Lễ Kim, `-013` 1 Đậu=10/Cơm mất — tất cả đều có trong quote. |
| Cao #2 — PR #3 mâu thuẫn Vòng Quay thiếu claim bài 3473 | **Đạt** | Thêm claim `-018` riêng cho bài 3473 (đăng 16/12/2026, đợt 17–21/12/2026) với quote đầy đủ: Vòng Quay Đặc Biệt nạp 500 trần 5000/ngày, Vòng Quay Vật Phẩm 1 miễn phí/ngày, tiêu đủ 1000 Vàng/Lễ Kim thêm lượt tối đa 20/ngày. `conflicts` hai phía `-006`/`-018` khớp nhau. Đồng thời tách Đập Trứng 3473 thành `-019` và Nạp Thẻ Trả Lễ 3479 thành `-020`, không gộp đợt. |
| Cao #3 — PR #4 CM-007 vượt quote (Thần Mộc–Cánh Ninja) | **Đạt** | `quote_or_scene` CM-007 nay chứa nguyên cụm liên kết: "tính năng Thần Mộc độc quyền liên kết […] cánh Ninja" kèm vế tăng thuộc tính PvE; claim hạ đúng mức chưa rõ quan hệ cơ chế hay cách viết gộp, và `conflicts` ghi cách đặt dấu câu khác ở 2GAME.VN ("liên kết Linh Thú, cánh Ninja"). Không còn khẳng định vượt quote. |

### Trung D001 thuộc PR #3/#4

| Lỗi D001 | Kết luận | Bằng chứng |
|---|---|---|
| Trung #7 — PR #4 đoạn snippet chính thức không nhãn/URL/quote | **Đạt** | Đoạn snippet đã rút toàn bộ khẳng định, chuyển thành 4 câu hỏi mở thuần túy ở Nhóm 4 (Vòng Quay, Mèo Trả Lễ, giá búa, xóa/bảo lưu), ghi rõ không đưa vào JSON. Không còn khẳng định không nhãn. |
| Trung #8 — PR #4 thiếu inventory + cảnh báo 568E | **Đạt một phần, còn tồn tại về độ phủ** | Cảnh báo đồng nhất phiên bản đã có và rõ: KisuGame/2GAME.VN viết về "Naruto 568E" (Funtap/568E, cập nhật 22/12/2020), blog 2016, chưa chứng minh trùng client 568Play 2026; cả 9 claim đều mang giới hạn này trong `conflicts`. Vị trí kiểm tác giả/ngày đăng đã ghi (đầu bài, hộp thông tin, cuối bài, chân trang). Nhưng inventory truy vấn gốc **vẫn không có mẫu số**: báo cáo thành thật ghi lượt gốc không ghi số truy vấn/kết quả sàng lọc và lượt sửa không bịa lại — đúng cách xử lý, nhưng hệ quả là các câu "không tìm thấy" của PR #4 vẫn chỉ có nghĩa "không có trong 3 nguồn đã mở", không dùng làm bằng chứng không tồn tại. |
| Trung #9 — PR #3 đếm bài/giao tập/`accessed_at`/`effective_date` 845 | **Đạt** | "Ba bài chưa đọc" (3471, 3463, 3457) nhất quán; inventory ghi rõ 29 tiêu đề danh mục và 16 URL tìm kiếm **chưa đối chiếu giao nhau**, không cộng thành 45; `accessed_at` ghi rõ là dấu thời gian theo lô ở `accessed_at_note` từng claim (17 claim gốc 16:43, 3 claim bổ sung 17:19); claim `-015`–`-017` có `effective_date_note`: 2016-01-13 lấy từ nội dung bài 845, `published_at: null` vì bản chữ không hiển thị ngày đăng. |
| Trung #11 — PR #4 `M22/F023` sai mã | **Đạt** | Đã sửa thành `M20/F023` cả trong CM-004 `client_check_question` và mục ưu tiên số 5; khớp `QUEUE.md` (M20 = F015 F021 F023 F026). |

### Thấp D001 thuộc PR #4

| Lỗi D001 | Kết luận | Bằng chứng |
|---|---|---|
| Thấp #13 — ngày 22/12/2020 không trong quote; trùng thông cáo CM-003/006/007 | **Đạt** | CM-005/CM-006/CM-008 quote đều chứa mốc 22/12/2020. Trùng lặp đã đánh dấu trong JSON (`conflicts` của CM-003/CM-006/CM-007) và trong `.md`: một ý "Thần Mộc tăng thuộc tính PvE" đăng lại, không phải ba kiểm chứng độc lập. |

### Các lỗi D001 còn lại đã được D002 chạm tới (ghi nhận để khép vòng)

- Trung #4/#5/#6 (M02 gốc): **đạt ở PR #9** — Chi tiết mục 1–6 đã chép (làm mới tiêu phí 200 Vàng/lần, không phải 100; Đập nhiều 2400 Vàng/lần đập toàn bộ), phân biệt rõ 2400 là giá đập toàn bộ theo Chi tiết mục 6 chứ không chỉ là trạng thái hiển thị, Shop Kẹo mở được tới trang 1/5, tab Quay Vật Phẩm chuyển được ở lần bấm thứ hai, không suy loại tiền từ lịch sử toàn SV (tooltip ô không hiện nên ghi chưa xác định). Câu hỏi Kẹo bảo lưu/xóa **vẫn chưa có đáp án**: Chi tiết mục 7–9 và Shop trang 1 không ghi, trang 2–5 chưa mở được (blocked, hai lần bấm an toàn).
- Trung #10 (PR #6 thiếu ngày/nguồn `name`): **đạt ở PR #12** — bài 2085 đăng 30-08-2020, bài 2091 đăng 31-08-2020 (kèm quote "Ngày đăng"), `extracted_at: 2026-12-30`, `name` ghi rõ lấy từ nhãn mục bài viết (`official_web_text`), trường trong ảnh là `official_web_image`, đối chiếu 60/60 và 111/111 khớp nhãn.
- Thấp #12 (M02): **đạt phần lớn** — có dòng kiểm kê tab/trang trong `remaining`, số lần thử an toàn ghi rõ (Shop phân trang hai lần, tab Vật Phẩm lần thứ hai). Điều kiện "kịp thời sử dụng" của lượt miễn phí có trong quote web (`-006`/`-018`) nhưng không có trong chữ tab client đã chép ở PR #9 dòng 8 — giữ cả hai vế, chưa kết luận client bỏ điều kiện.
- Thấp #14 (index 24/57/58 bài 2085): **đạt một phần** — PR #12 kiểm lại: index 24 và 57 tên trong ảnh đọc đủ, ghi chú `[bị cắt]` không còn đúng và **đề xuất** sửa; index 58 `[bị cắt]` đúng, tên đầy đủ chỉ từ nhãn bài. Nhưng tệp `images-2085-tlt.json` đã merge **chưa được sửa trực tiếp** (PR #12 ghi rõ chờ người duyệt) — người dùng dữ liệu phải đọc kèm `recheck_2085_cut_name_notes` mới không bị hai ghi chú cũ đánh lừa.

## 2. Quyền riêng tư — rà 100% các PR D002 nêu trên

Đã rà toàn bộ nội dung tệp trong diff, PR body và tên nhánh của PR #3, #4, #8, #9, #10, #11, #12, #13, #14, #15, #17, #18. Tên nhánh đều đúng quy cách (`muse/<run>`, `research/<topic>-20261230`), không chứa dữ liệu riêng. Không thấy email, token, cookie, mật khẩu, ID/máy chủ cá nhân, bang hội, đội hình cá nhân, ảnh client hay lịch sử giao dịch của tài khoản quan sát. Các lần xuất hiện của từ chỉ dữ liệu riêng trong PR body/tệp đều nằm trong câu tuyên bố đã lọc — **trừ hai điểm sau**:

1. **Cao — PR #12 còn một chuỗi giống nickname trong ảnh chính thức.** Trong `event-tables-3483-20261230.json`, ảnh `image_index: 22` (Hoan Lạc Tầm Bảo), trường `notes` chép nguyên một chuỗi chữ ở góc trái trên ảnh có dạng nickname người chơi (QA không chép lại chuỗi đó trong báo cáo này để không lan truyền thêm). Điều này mâu thuẫn trực tiếp với `note` của chính tệp ("Tên riêng trong lịch sử thưởng đã lược") và `privacy_note` của `images-meta-2085-2091-20261230.json` ("Không có nickname… tên riêng thấy trong ảnh chính thức đã lược hoặc ghi [không đọc rõ]"). Các chỗ khác trong PR #12 làm đúng (lịch sử thưởng toàn SV ở ảnh 3 đã lược tên, ảnh 3313 đã lược nickname góc trái). Vì PR #12 đã merge, cần một PR sửa riêng lược chuỗi này khỏi tệp; lưu ý sửa tệp không xóa được chuỗi khỏi lịch sử git/nhánh cũ — người duyệt quyết định mức xử lý lịch sử.
2. **Trung — tử số bộ đếm cá nhân còn trong `quote` client.** PR #9 dòng 7 quote chứa tử số kèm trần ngày Vòng Quay (dạng tử số/mẫu số) trong khi `finding` nói không chép tử số cá nhân; PR #14 dòng 1 quote chứa dòng hoàn thành hôm nay kèm tử số cá nhân. Đây là trạng thái tài khoản quan sát tại thời điểm xem, thuộc nhóm chỉ số tài khoản mà `AGENTS.md` yêu cầu không đưa lên repo công khai. Review của người duyệt đã ghi lưu ý nhỏ này ở cả hai run; QA nâng thành lỗi cần sửa ở các run sau (chỉ chép mẫu số/trần), và không lặp lại tử số trong các báo cáo sau. Các bộ đếm dạng "0/…" trong PR #12 là chữ trong ảnh chính thức công khai (ảnh mẫu của nhà phát hành), không phải tài khoản quan sát — không tính là rò rỉ, nhưng cũng không dùng làm trạng thái của bất kỳ tài khoản nào.

Ngoài hai điểm trên, quyền riêng tư đạt: client reports không chép tên người chơi trong lịch sử toàn SV, không mở Lịch sử cá nhân/thư/chat; research reports chỉ có tên ấn phẩm/blog công khai và URL công khai.

## 3. Kiểm tương đương `muse.py check` cho mọi PR `muse/*` D002 + trùng M04

QA **không chạy trực tiếp `tools/muse.py` từ bản clone**; script Python của chính QA mô phỏng đúng các quy tắc đã đọc trong `tools/muse.py` (trường bắt buộc, định dạng run, 1–40 dòng, phạm vi F theo `QUEUE.md`, `at` trong cửa sổ 45 phút từ giờ run, `seen` phải có quote sạch không chứa mẫu rủi ro/`tttt`/`x/9999`, `blocked` quote rỗng và phải có `remaining`, giới hạn độ dài 600/200, tệp ≤ 64 KiB, không trùng khóa JSON). Mỗi PR client chỉ thêm đúng 1 tệp `reports/<run>.json`.

| Run (PR) | Kết quả kiểm tương đương | Ghi chú nội dung |
|---|---|---|
| M02 bổ sung `M02-20261230-170754` (#9) | **OK 9 rows, 1 blocked** (8 seen) | Dòng 5 số lượng "5" của ô đầu Shop không nằm trong quote (giới hạn 400/giá 200 nằm ở dòng 4); review đã loại dòng 5 và dòng 6 blocked, duyệt 7 dòng. |
| M03 `M03-20261230-165439` (#8) | **OK 18 rows, 1 blocked** (17 seen) | Dòng 14 ba số trần F069 (100000/5000/100000) không nằm trong quote (quote chỉ có nhãn, số bị cắt khỏi trích); review đã loại dòng 14 và dòng 6 blocked, duyệt 16 dòng. Các mốc tặng thêm thấp hơn mốc trước (F075/F089) được giữ nguyên số hiển thị, không tự sửa — đúng. |
| M04 bản 1 `M04-20261230-171428` (#10) | **OK 11 rows, 2 blocked** (9 seen) | Dòng 3 số lượng đạo cụ (3 và 1) không nằm trong quote; F085 blocked vì bảng Tiền Trang không đóng được. Review `again`, duyệt 8 dòng. |
| M04 bản 2 `M04-20261230-171747` (#11) | **OK 25 rows, 1 blocked** (24 seen) | Dòng 4 lượng icon đạo cụ 10/20/30/40/50 không nằm trong quote; review đã loại dòng 4 và dòng 25 blocked, duyệt 23 dòng. Phân số "03/02" giữ nguyên văn, không tự sửa thành 1/10 — đúng. |
| M05 `M05-20261230-181642` (#14) | **OK 12 rows, 2 blocked** (10 seen) | Không dòng seen nào có số vượt quote. Blocked: mô tả từng nhiệm vụ/giờ reset F054, tab Chế tạo/Thăng cấp F036. |
| M06 `M06-20261230-182218` (#15) | **OK 13 rows, 1 blocked** (12 seen) | Dòng 4 nhắc "Ngọc Vương Giả" và "4 trang" không có trong quote; dòng 7–10 số lượng nguyên liệu Kukuo-Han (1/500/700/90) không đưa vào quote — đây là chi phí quyết định chi tài nguyên nên không được dùng cho tới khi run bổ sung chép số lượng vào quote. Review `again`, duyệt 7/13 dòng; `DISPATCH` D005 đã giao run M06 bổ sung đúng điểm này. |
| M07 `M07-20261230-183201` (#18, còn mở) | **OK 17 rows, 1 blocked** (16 seen) | Ngọc Né tránh cấp 13–17: +25.0/+30.0/+35.0/+42.0/+50.0%, mỗi dòng quote đỡ đúng số của dòng đó (bước nhảy 7/8 điểm ở dòng 15–16 là phép trừ từ dòng trước, ghi rõ). Blocked: Ngọc đỡ đòn cấp 13–17 chưa đọc vì mất phiên; không suy từ dãy Né tránh — đúng. Công thức ghép từng cấp và phân biệt ngọc thường/đặc biệt vẫn còn trong `remaining`. |

### Trùng M04 #10 vs #11 — khác biệt và khuyến nghị

- **Hai worker chạm client đồng thời, vi phạm khóa độc quyền client.** Hai run cùng mã M04, giờ run cách nhau khoảng 3 phút (17:14:28 và 17:17:47), quan sát chồng lấn trong cùng khoảng 17:14–17:24; review của cả hai run đều ghi nhận trùng phiên. Đây là lỗi quy trình mức **Cao** dù nội dung không gây hại: khóa "tối đa 01 client-auditor tại mọi thời điểm" trong `AGENTS.md`/`DISPATCH.md` đã không được giữ ở lượt này.
- Khác biệt nội dung: #10 (11 dòng) xem F067 hai tab + F073 hai tab nhưng **không mở được F085** (bảng Tiền Trang không đóng được, blocked) và không đọc Chi tiết giá phần quỹ; #11 (25 dòng) xem đủ 3/3 mục, 2/2 tab mỗi mục, đọc Chi tiết F073 (giá 1000 Vàng/phần, sàn 800, gửi thư 00:30, phân số 03/02), tooltip đạo cụ thẻ mèo 1000 Vàng và toàn bộ F085 (kỳ trồng/trả lễ, lịch 1/1–1/5, bỏ lỡ không đền bù). Số liệu trùng nhau giữa hai bản (thang Tiền vô như nước, bậc lãi quỹ, hạn Mèo/Tiền Trang) khớp nhau, không mâu thuẫn.
- **Khuyến nghị: giữ #11 (`M04-20261230-171747`) làm bản chốt M04** — đúng trạng thái review hiện tại (`accepted` 23/25 dòng); #10 giữ làm lịch sử (`again`, phần thiếu đã bổ sung ở #11). Cả hai đã merge nên không cần đóng/merge thêm gì; QA không tự đóng hay merge. Bài học quy trình: Coordinator phải kiểm chắc không còn client-auditor nào đang chạy trước khi mở lượt client mới (điểm này `DISPATCH` D005 đã nhắc lại).

## 4. Đối chiếu chéo 4 tầng nguồn

Nhãn nguồn không bị trộn trong các tệp đã rà: PR #3/#13/#17 `official_web_text` 20/20, 8/8, 13/13 kèm URL; PR #4 `community_unverified_on_client` 9/9, `guide_assertion` 9/9; PR #12 ảnh `official_web_image` 28/28 và 33/33 kèm URL ảnh gốc, chỗ mờ ghi `[không đọc rõ]`, metadata phân biệt rõ `name` là `official_web_text` còn trường trong ảnh là `official_web_image`; client reports là `client_seen` qua `reports/`. Claim vượt quote còn lại tập trung ở client finding (mục 3) và đã bị review loại khỏi tập duyệt; research claim của PR #3/#13 không còn số vượt quote, PR #17 chỉ có điểm nhỏ ở claim `-012` (số "2 bài" suy từ việc liệt kê hai tiêu đề trong quote — chấp nhận được, ghi nhận mức Thấp).

### Vòng Quay — mâu thuẫn chưa giải quyết, client khớp một phía web và lệch phía còn lại

| Điểm | `client_seen` PR #9 (đợt 27–31/12/2026) | `official_web_text` bài 3483 (cùng đợt, claim `-006`) | `official_web_text` bài 3473/3463 (đợt trước, claim `-018`, batch2 `-003`) | `official_web_image` ảnh 3483 (PR #12, image_index 3) |
|---|---|---|---|---|
| Tên vòng nạp / trần nạp | Quay **Đặc Biệt**, nạp đủ 500 Vàng/lượt, trần ngày mẫu số **5000** | Vòng Quay **Vàng**, nạp 500, trần **20**/ngày | Vòng Quay **Đặc Biệt**, nạp 500, trần **5000**/ngày | Chữ trong ảnh: "Vòng Quay Vàng" / "Vòng Quay Lễ Kim"; số sau "Mỗi ngày nhiều nhất nhận" bị che `[không đọc rõ]` |
| Tên vòng miễn phí/tiêu | Quay **Vật Phẩm**, 1 miễn phí/ngày | Vòng Quay **Lễ Kim**, 1 miễn phí/ngày | Vòng Quay **Vật Phẩm**, 1 miễn phí/ngày | Lịch sử thưởng trong ảnh ghi cả Lễ Kim x1888 và Vàng x688/1888 (mốc lịch sử 22/05/2020 trong ảnh, tên người đã lược) |
| Điều kiện tiêu thêm lượt | Tiêu **500** Vàng/Lễ Kim thêm 1 lượt, tối đa 20/ngày | Tiêu đủ **1000** Vàng/Lễ Kim, tối đa 20/ngày | Tiêu đủ **1000** Vàng/Lễ Kim, tối đa 20/ngày | Không đọc được điều kiện tiêu trong ảnh |
| Ô thưởng vòng miễn phí/tiêu | 10 ô số 58…8888, biểu tượng tờ tiền xanh, tooltip không hiện nên **chưa xác định loại tiền** | Không nêu ô | Không nêu ô | Cùng dãy số 58…8888 trên ô; lịch sử mẫu cho thấy cả hai loại tiền từng xuất hiện |

Kết luận QA: tên tab và trần nạp trên client đợt 27–31/12 khớp mô tả bài 3473/3463 (Đặc Biệt/5000/Vật Phẩm), **không** khớp chữ bài 3483 cùng đợt (Vàng/20/Lễ Kim) và ảnh bài 3483 cũng dùng tên Vàng/Lễ Kim — tức chữ/ảnh chính thức của bài 3483 và client hiện tại đang lệch nhau, chưa rõ bài viết dùng mẫu cũ, client đổi luật giữa đợt, hay hai vòng khác nhau. Điều kiện tiêu trên client là 500, thấp hơn mức 1000 ghi ở cả ba bài web. **Không dùng trần 20 hay mốc tiêu 1000 của bài 3483 để quyết định nạp/tiêu**; khi cần quyết định, lấy số client đã duyệt (nạp 500 trần 5000, tiêu 500 tối đa 20) và giữ mâu thuẫn này trong hồ sơ. Loại tiền của 10 ô Vật Phẩm vẫn chưa xác định từ client; lịch sử mẫu trong ảnh 2020 không chứng minh loại tiền hiện tại.

### Đập Trứng — giá đã chốt, hai điểm còn mở

- `client_seen` PR #9 + `official_web_text` 3483/3473/3463 khớp nhau: 1 búa miễn phí/ngày, 1 búa = 300 Vàng, 9 trứng, làm mới tiêu phí **200 Vàng/lần** trong Chi tiết, Đập nhiều **2400 Vàng/lần** mở toàn bộ. Số 2400 không còn mơ hồ.
- Điểm lệch mới từ tầng ảnh: `official_web_image` PR #12 image_index 14, chữ nền phía trái đọc được "Trực tiếp tiêu **100 Vàng** làm mới" — đây có thể là nút làm mới trực tiếp trên màn chính khác với "tiêu phí làm mới 200 Vàng" trong Chi tiết, hoặc chữ mẫu cũ trong ảnh. Client PR #9 ghi chưa thấy mức 100 trên giao diện đã xem. Giữ cả hai vế; chưa kết luận giá làm mới thực tế khi bấm nút trên màn chính (client-auditor không được bấm để thử giá).
- Kẹo/Huy Chương bảo lưu hay xóa sau đợt 31/12/2026 23:58: **cả bốn tầng vẫn chưa trả lời** (client Chi tiết mục 7–9 + Shop trang 1 không ghi, trang 2–5 blocked; web text không ghi; ảnh Shop Item không ghi hạn; cộng đồng 0 claim). Đây vẫn là khoảng trống quyết định nhất trước hạn đợt. Lệch 1 phút giữa client (23:58) và web (23:59) giữ nguyên cả hai.
- Giá Đập Trứng năm 2022 ở PR #17 claim `-008` (bài 2713: búa 100, làm mới 100, Đập nhiều 800) là giá đợt cũ, không suy giá hiện hành; đồng thời cho thấy mức 100 từng tồn tại ở đợt cũ, càng cần thận trọng với chữ "100 Vàng làm mới" trong ảnh 3483.

### Các đối chiếu khác

- **Ngọc 13–17:** `client_seen` PR #18 cho dãy Né tránh 13–17 đầy đủ; đỡ đòn 13–17 chưa đọc (blocked mất phiên). `community_unverified_on_client` PR #4 vẫn 0 số chi phí và tên Ngọc hợp kích/tập kích chưa phân xử; `official_web_image` bài 3313 có mục "Điều chỉnh thuộc tính ngọc" (image_index 18–22) và "Ngọc Vương Giả mới" (23–24) nhưng QA chưa đối chiếu từng ô với client — không dùng bảng ảnh 04/2026 thay số client hiện tại khi chưa kiểm. Công thức ghép ngọc từng cấp vẫn trống ở mọi tầng.
- **Cấm Thuật truyền thừa:** `official_web_text` claim `-016` (bài 845, 2016) và `community_unverified_on_client` CM-004 vẫn là cùng một văn bản gốc 2016, không phải hai kiểm chứng độc lập; tỷ lệ giữ lại vẫn không có ở tầng nào. PR #17 ghi nhận thêm tiêu đề bài update tháng 1/2016 và tháng 10/2018 chưa mở toàn văn.
- **Chỉ số ảnh 2085/2091:** nay đã có ngày bài 08/2020 và nguồn `name` rõ ràng, nhưng chỉ số năm 2020 chưa đối chiếu client hiện tại (Thông Linh Thú thuộc M24, trang bị thuộc M23 theo `QUEUE.md`) — không dùng để đổi đội/chi tài nguyên trước khi đối chiếu.
- **Bảng ảnh 3483/3313:** đếm khớp nội bộ (3483: 28 ảnh/197 dòng; 3313: 33 ảnh/231 dòng), mọi ảnh có URL gốc + `extracted_at`, chỗ che/mờ ghi `[không đọc rõ]`. Ô quà chỉ có biểu tượng chưa gán tên — đúng, không suy từ icon. QA chưa mở lại ảnh gốc nên chưa xác minh độc lập từng ô chép số.
- **Web batch2/batch3:** PR #13 (8 claim) quote đỡ đủ số/ngày; các mốc tháng 11/2026 lệch đợt ở bài 3463/3457/3471 được giữ nguyên trong `conflicts` và `effective_date: null` ở chỗ không chắc — đúng. PR #17 (13 claim, còn mở, ngoài phân công gốc D002) giữ cùng chuẩn; `effective_date` tháng 11 ở claim `-001`–`-003`, `-005` đi kèm cảnh báo lệch đợt trong `conflicts`, không dùng làm mốc hiệu lực chắc chắn. Inventory batch3 ghi rõ giao tập 16 URL ứng viên (9 tin-tuc trong khoảng quét danh mục, 7 su-kien ngoài quét đó) — khép được phần giao tập còn treo từ PR #3 ở mức mục + khoảng ngày.

## 5. Lỗi còn lại theo mức nghiêm trọng

Quy ước như QA D001: **Cao** = chặn dùng/merge hoặc vi phạm quy tắc cứng; **Trung** = phải sửa/lưu ý trước khi dùng làm tri thức; **Thấp** = sửa khi tiện.

### Cao

1. **PR #12 còn chuỗi giống nickname trong `event-tables-3483-20261230.json` image_index 22** (mục 2.1), trái với tuyên bố đã lược của chính tệp. Đã merge — cần PR sửa lược ngay; lịch sử git vẫn còn chuỗi, người duyệt quyết định xử lý.
2. **Trùng M04 #10/#11 — hai client-auditor chạm client đồng thời** (mục 3), vi phạm khóa độc quyền client. Nội dung giữ #11 làm bản chốt, #10 làm lịch sử; quy trình phải siết kiểm tra trước khi mở lượt client mới.

### Trung

3. Tử số bộ đếm cá nhân trong quote PR #9 dòng 7 và PR #14 dòng 1 (mục 2.2) — run sau chỉ chép mẫu số/trần.
4. Finding vượt quote ở client: M02 bổ sung dòng 5, M03 dòng 14, M04 #10 dòng 3, M04 #11 dòng 4, M06 dòng 4 và 7–10 (số lượng nguyên liệu Kukuo-Han 1/500/700/90 chưa có trong quote nên chưa dùng để quyết định ghép). Review đã loại các dòng này khỏi tập duyệt; M06 bổ sung đã được giao ở D005.
5. Mâu thuẫn Vòng Quay client ↔ bài 3483 (tên/trần) và điều kiện tiêu 500 (client) so với 1000 (web) chưa giải quyết; loại tiền 10 ô Vật Phẩm chưa xác định; Kẹo/Huy Chương bảo lưu/xóa chưa có đáp án ở tầng nào; chữ "100 Vàng làm mới" trong ảnh 3483 chưa phân xử với 200 Vàng trong Chi tiết/client.
6. Độ phủ PR #4 vẫn không có mẫu số truy vấn gốc (đã ghi thành thật); "không tìm thấy" của PR #4 không phải bằng chứng không tồn tại. Chỉ số ảnh 2085/2091 là dữ liệu 08/2020 chưa đối chiếu client.

### Thấp

7. PR body #3 vẫn ghi "17 claims" trong khi tệp đã có 20 claim sau sửa D002 (body không được cập nhật theo commit sửa); PR body #4 không ghi số claim mới nhưng không sai số. Chỉ là dấu vết mô tả, không ảnh hưởng dữ liệu.
8. Ghi chú `[bị cắt]` index 24/57 trong `images-2085-tlt.json` đã merge chưa sửa trực tiếp, mới có đề xuất ở PR #12.
9. PR #17 claim `-012` số "2 bài" suy từ liệt kê; `effective_date` tháng 11/2026 ở vài claim batch3 phải đọc kèm cảnh báo lệch đợt. PR #17/#18 còn mở tại thời điểm cắt, ngoài phân công gốc D002 — QA chỉ ghi nhận, không khuyến nghị merge thay người duyệt.

## Khuyến nghị

- Ưu tiên 1: PR sửa lược chuỗi giống nickname ở PR #12 image_index 22; rà lại toàn bộ notes ảnh 3483/3313 theo cùng tiêu chí trước khi trích dẫn tiếp.
- Giữ #11 làm bản chốt M04, #10 làm lịch sử; siết khóa độc quyền client ở các đợt sau (kiểm side chat client-auditor đang chạy trước khi mở lượt mới).
- Client tiếp theo theo `remaining` đã có: M06 bổ sung (số lượng vào quote + Gai Cực Hạn), M07 bổ sung Ngọc đỡ đòn 13–17 khi có phiên mới do chủ tài khoản mở, M08 khi phiên Basilisk ổn định; M02 trang 2–5 Shop Kẹo và tooltip ô Vật Phẩm nếu còn kịp trước hạn đợt — không bấm thử giá, không tiêu lượt.
- Không dùng trần/mốc tiêu Vòng Quay của bài 3483, giá Đập Trứng 2022, chỉ số ảnh 2020 hay bảng ảnh 3313 để quyết định chi tài nguyên trước khi đối chiếu client tương ứng.

## Phần chưa kiểm được

- QA không mở lại URL nguồn chính thức/cộng đồng và từng ảnh gốc 3483/3313/2085/2091, nên việc chép số/trích gốc chưa được xác minh độc lập tại nguồn; kết luận "đạt" ở mục 1 là đạt về khớp claim↔quote, nhãn nguồn, mẫu số và quyền riêng tư trên diff.
- M08 chưa có PR; Ngọc đỡ đòn 13–17, công thức Gai Cực Hạn, trang 2–5 Shop Kẹo, loại tiền ô Vật Phẩm và số phận Kẹo/Huy Chương vẫn chưa có bằng chứng.
- PR #17/#18 còn mở và `main` đã sang D005 trong lúc QA chạy; trạng thái merge sau thời điểm cắt không nằm trong báo cáo này.
