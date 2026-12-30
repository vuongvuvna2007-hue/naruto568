# QA cross-check D013 — phản biện đối kháng cụm PvP PR #31 (M22), #32 (M24), #33 (M25), #34 (M23), #35 (M13) (30/12/2026)

Người kiểm: `qa-verifier` (không chạm client game, không mở lại game, không đăng nhập, không chạy thêm mã M nào). Đợt `D013-20261230-2210` (`PVP_FOCUS_SPRINT_FINALE`, `campaign_status: ACTIVE`); commit mới nhất sửa `DISPATCH.md` trên `main` là `f69bff0dc3e2e546ca471235616d9be402b03ed2`, author và committer đều `vuongnguyen16` (thuộc danh sách tin cậy) — đã tự kiểm lại trước khi làm theo dispatch. Kiểm chống trùng ở đầu lượt: PR đang mở duy nhất là #33 (M25), chưa có nhánh hay PR `research/qa-crosscheck-d013-20261230` nào. PR #31/#32/#34/#35 đã merge vào `main` nên nhận định cho bốn mã đó là ghi chú hậu kiểm cho `reviews/`/tích hợp và lượt bổ sung; PR #33 còn mở nên nhận định cho M25 là điều kiện trước merge.

Phạm vi kiểm 100% từng dòng, tổng 42 dòng (41 `seen`, 1 `blocked`): `reports/M22-20261230-213000.json` (PR #31, đã merge, head nhánh `011f1409deffdea87df652758c3f06db2082301e`, 13 dòng), `reports/M24-20261230-214000.json` (PR #32, đã merge, head `142b7bf70ecc9f85c0b94103749adbae1efa3f40`, 9 dòng), `reports/M25-20261230-214400.json` (PR #33, đang mở, head sau sửa `802f2837e5cd48df28ef480f6ece53bcbb99dd04` trên nhánh `muse/M25-20261230-214400`, 8 dòng), `reports/M23-20261230-215300.json` (PR #34, đã merge, head `9e304af08cce268ec96aee74132f28e976c52211`, 8 dòng), `reports/M13-20261230-215900.json` (PR #35, đã merge, head `b39b527a0d91f5ec777b9f1b1776a85e803d55db`, 4 dòng). Bốn báo cáo đã merge lấy từ `main` tại `f69bff0`; M25 lấy từ head PR #33 nêu trên.

## Kiểm cấu trúc (chạy thật `python3 tools/muse.py check` sau khi đã đọc `tools/muse.py` và xác nhận script chỉ kiểm offline)

| Run | Dòng | Mã F | Khoảng `at` so với giờ `run` | 1 PR = 1 tệp | `muse.py check` |
|---|---|---|---|---|---|
| M22-20261230-213000 | 13 seen / 0 blocked | F022×3, F024×4, F025×3, F029×3 | 21:30:51–21:34:43 (+07:00) | đúng | `OK 13 rows, 0 blocked` |
| M24-20261230-214000 | 9 seen / 0 blocked | F032×3, F041×3, F044×3 | 21:40:30–21:43:44 (+07:00) | đúng | `OK 9 rows, 0 blocked` |
| M25-20261230-214400 | 8 seen / 0 blocked | F040×4, F046×2, F062×2 | 21:45:15–21:47:04 (+07:00) | đúng, diff so với base chỉ thêm tệp báo cáo | `OK 8 rows, 0 blocked` |
| M23-20261230-215300 | 8 seen / 0 blocked | F027×2, F030×3, F034×1, F037×2 | 21:54:35–21:57:27 (+07:00) | đúng | `OK 8 rows, 0 blocked` |
| M13-20261230-215900 | 3 seen / 1 blocked | F048×3, F105×1 (blocked) | 22:00:58–22:01:16 (+07:00) | đúng | `OK 4 rows, 1 blocked` |

- Cả năm báo cáo: đúng bộ trường, `read_only: true`, `privacy_checked: true`, mọi `at` có `+07:00` và nằm trong 45 phút của phiên, không vượt trần 40 dòng, mã F thuộc đúng nhiệm vụ trong `QUEUE.md`, không trùng khóa JSON. Cả năm đều có dòng môi trường `Basilisk + Flash NPAPI 32.0.0.371` trong `remaining` — giữ được điểm đã sửa từ QA D008/D010.
- **Sửa PR #33 đạt yêu cầu kỹ thuật của D013:** `quote` trợ giúp Pháp Khí đã tách thành ba dòng (396/262/226 ký tự, đều dưới trần 600 và dưới mức 500 dispatch yêu cầu); hai nhãn trạng thái tài khoản bị lược khỏi `quote` theo đúng chỉ thị; kiểm độc lập cho `OK 8 rows, 0 blocked`. Không còn lỗi CI cấu trúc nào chặn merge ở M25; điểm còn lại ở M25 là nội dung dòng 8 (xem dưới).
- **P2 — thứ tự `at` không đơn điệu:** M22 các dòng F025 mang giờ sớm hơn các dòng F024 đứng trước chúng; M24 dòng 6 sớm hơn dòng 5 vài giây; M25 ba dòng trợ giúp trùng cùng một giây và M13 hai dòng trợ giúp trùng cùng một giây. Không bác nội dung, nhưng không dùng các mốc này để suy thứ tự thao tác chi tiết.

## Quyền riêng tư (rà 100% quote/finding/path/remaining; chỉ mô tả loại, không chép lại giá trị cá nhân)

- **Không có P0 rò rỉ định danh:** không nickname, không server/ID cá nhân, không số dư, không chiến lực, không tên đối thủ, không bang hội, không email/token/cookie/URL phiên trong cả 42 dòng. Tên nhân vật/thú trong game thuộc phần được phép ghi.
- **P1 — M24 dòng 1 và 3 dính trạng thái tài khoản (đã xử lý đúng ở review):** dòng 1 có bộ đếm dạng x/y của tổ hợp đã kích hoạt, dòng 3 có trạng thái đã chiêu mộ kèm mức Tình bạn hiện tại. Review M24 đã loại đúng hai dòng này khỏi `accepted_rows` (duyệt 7/9); QA đồng ý, hai dòng không được tích hợp. Vì báo cáo đã merge, chữ vẫn nằm trong lịch sử repo — không lặp lại giá trị ở đây, và các báo cáo sau phải lược cụm trạng thái khỏi `quote` ngay từ đầu như cách sửa PR #33 đã làm.
- **P2 — trạng thái tài khoản còn sót ở các dòng đã duyệt (không tích hợp phần trạng thái):** M22 dòng 6 ghi nhãn đã trang bị kỹ năng giác tỉnh; M24 dòng 6 ghi cấp hiện tại của ba Hồn Trận và dòng 8 ghi thú đang theo sau kèm nút bỏ theo sau (tên thú trong `quote` là đội hình hiện tại, `finding` đã không chép tên — đúng); M23 dòng 1 ghi lượng Exp/năng lượng mỗi phút phụ thuộc cấp cây hiện tại, dòng 3 ghi trạng thái đã đầy cấp của cánh kèm các phần trăm ở trạng thái đó, dòng 6 ghi thuộc tính cấp sau phụ thuộc cấp Chakra hiện tại; M25 dòng 1 là tooltip một vật phẩm cụ thể kèm cấp cường hóa và thuộc tính của vật phẩm đó. Đây không phải định danh nhưng là tiến độ/vật phẩm tài khoản; khâu tích hợp chỉ lấy cơ chế và mốc niêm yết, không diễn đạt thành sự kiện về tài khoản. Lưu ý cùng loại áp cho ghi chú `reviews/` của cụm này: một số ghi chú duyệt có nhắc lại giá trị trạng thái khi giải thích lý do loại/giới hạn dòng — nên mô tả loại thay vì chép giá trị ở các review sau.
- Điểm làm đúng cần giữ: M22 dòng 5, M23 dòng 1/3/6 và M13 dòng 1 chủ động ghi không chép số hiện có/hạng cá nhân; M25 sau sửa đã lược nhãn kích hoạt và nhãn chưa đạt điều kiện chuyển sinh khỏi `quote`.

## PR #31 — M22 (F022/F024/F025/F029): `accepted` 13/13 giữ nguyên cho các dòng, kèm P1 độ phủ

- Dòng 1, 2, 5, 7, 8, 9, 11, 13 khớp `quote ↔ finding` về số và điều kiện: mốc mở Thần Dụ theo chuyển sinh, nguồn nguyên liệu Thần Trang, ví dụ kỹ năng giác tỉnh với ngưỡng máu/phần trăm sát thương/phí Bạc, mở Vật Chủ Giác Tỉnh cấp 100 và lần dò miễn phí sau CD, thí luyện Bảo Cụ theo ngày và mốc Huy Dạ Chi Lực tiêu Vàng làm mới, Mê Cung tốn điểm hành động/làm mới 00:00/bảo lưu offline, Pháp khí bậc 5 trở lên mới thăng bậc và không dùng Lễ Kim.
- **P1 — độ phủ so với câu hỏi QUEUE và kiểm kê `remaining`:** `remaining` liệt kê tab Linh Chú của Tiên Nhân Bảo Cụ trong kiểm kê nhưng không có dòng quan sát nào cho Linh Chú; Thần Chú (dòng 3) và Cường Hóa Bảo Cụ (dòng 10) mới ở mức nhãn, chưa có chỉ số/mốc nâng/điều kiện chuyển; Thần Khí mới đọc Trang bị/Thăng bậc, chưa đọc Thăng cấp/Chuyển đổi/Phân giải ngoài chi phí tăng cấp đã ghi thiếu. `remaining` thừa nhận một phần (chỉ số khi chưa chọn vật phẩm, chuyển kỹ năng khi đổi tướng, chi phí tăng cấp Thần Khí) nhưng bỏ sót Linh Chú và ba tab Thần Khí còn lại. Không diễn đạt `accepted` 13/13 thành đóng trọn mọi câu hỏi M22.
- **P2 — finding vượt nhãn ở dòng 3, 4, 6:** dòng 3 suy chức năng chuyển trang bị cũ thành mới từ bốn nhãn; dòng 4 thêm "mảnh kỹ năng" và "thời gian chờ" không nằm trong `quote` của dòng (dòng 7 đỡ được phần mảnh/CD, nhưng từng dòng phải tự đứng); dòng 6 tổng quát hóa thành mỗi ninja một kỹ năng thường và một đặc biệt từ nhãn đã trang bị, đồng thời gộp hai mô tả kỹ năng thành ví dụ chung nên chưa rõ số nào thuộc loại kỹ năng nào. Hạ các mệnh đề này xuống mức nhãn đã thấy khi tích hợp.
- **P2 — số/điều kiện rơi khỏi finding hoặc chưa rõ:** dòng 5 chưa ghi số lượng từng loại mảnh yêu cầu hợp thành (chỉ ghi ba loại mảnh) và `remaining` không ghi khoảng trống này; dòng 8 bỏ số lần thí luyện mỗi ngày và `quote` chưa phân biệt mỗi mốc chuyển sinh một lần hay tổng một lần; dòng 11 trợ giúp Mê Cung nhảy mục (thiếu mục 3) mà `remaining` không ghi. Tích hợp lấy số từ `quote`, không tự phân giải các chỗ chưa rõ.

## PR #32 — M24 (F032/F041/F044): `accepted` 7/9 đúng, loại dòng 1 và 3 giữ nguyên

- Dòng 2, 4, 6, 7 là lõi dùng được: hiệu quả siêu cấp Trợ Thủ 1 theo số tổ hợp kích hoạt, phạm vi bốn hoạt động Vĩ Thú cộng thuộc tính, thuộc tính Hồn Trận hiệu quả dù không dùng sau khi mở, công thức tổng thuộc tính Thông Linh Thú theo tỉ lệ thú phụ 1–4 con.
- **P1 — độ phủ phân biệt ba hệ:** QUEUE yêu cầu phân biệt thú triệu hồi/liên kết/thông linh, chủ động/bị động, phạm vi và tài nguyên. Báo cáo chưa có chữ trực tiếp cho kỹ năng chủ động của Vĩ Thú trong trận (đã ghi trong `remaining`), điều kiện mở Trợ thủ 2–5 (đã ghi), điều kiện kích một tổ hợp Liên Kết Linh Thú, và các tab Tụ hồn/Luyện hồn của Vĩ Thú cùng Bồi dưỡng/Tiến hóa/Tu luyện của Thông Linh Thú mới xuất hiện dạng nhãn. Chưa chốt trọn M24 ở mức phân biệt hệ.
- **P2 — dòng 2 finding làm rơi toàn bộ số và chưa rõ cộng dồn:** năm mức hiệu quả theo số tổ hợp đều có phần trăm trong `quote` nhưng không vào `finding`; `quote` chưa nói các mức cộng dồn hay thay thế nhau, không tích hợp thành tổng. Lấy số từ `quote`.
- **P2 — dòng 4, 5, 7 diễn giải cần giữ ở mức quote:** "mỗi cấp 10 huyễn hóa 1 lần" được finding đọc thành mỗi 10 cấp một lần; dòng 5 chỉ liệt kê dạng Tiên 5–10 đuôi trong trang đã xem, các dạng thấp hơn và điều kiện huyễn hóa chưa ghi thiếu trong `remaining`; công thức dòng 7 có cụm chữ khó hiểu ở phần thú phụ, tỉ lệ 20/25/30/40% rõ nhưng cơ số áp tỉ lệ chưa hoàn toàn rõ chữ.
- **P2 — dòng 9 số 0 là placeholder:** EXP nhận và phí Bạc/Vàng hiển thị 0 vì chưa chọn thú; `finding` đã ghi đúng giới hạn này, tích hợp không được đọc thành nuốt miễn phí. Tỉ lệ truyền EXP còn thiếu đã ghi trong `remaining` — đúng.

## PR #33 — M25 (F040/F046/F062) sau sửa: kiểm cấu trúc xanh, đề nghị sửa finding dòng 8 trước merge

- Dòng 1–7 dùng được ở mức cơ chế: Pháp khí bậc cao chỉ ninja phẩm chất tương ứng mặc được và các mốc cấp có thuộc tính thêm, mở Pháp Khí sau nhiệm vụ chính cấp 29, chuyển hoán tiêu hao phù, thăng bậc lên phẩm chất cao hơn tốn Vàng, tiềm năng đổi đạo cụ thành EXP và đạo cụ mất vĩnh viễn, điều kiện ba lần chuyển sinh theo cấp ninja và cấp tiềm năng, sự kiện Gia Tộc theo mốc tích nạp từng tộc và mốc toàn máy chủ mở thưởng tộc cuối.
- **P1 — dòng 8 finding vượt quote, nên sửa trên chính nhánh PR #33 trước merge:** `finding` khẳng định vòng Chakra có số ô và chia bốn tộc, nhưng `quote` không ghi số ô nào; đồng thời `finding` bỏ các mốc Vàng mở từng tộc (quote có đủ bốn mốc tăng dần) và gán đơn vị Vàng cho chi phí đi bước trong khi `quote` chỉ ghi số bước kèm số, không ghi đơn vị. Sửa `finding` bỏ mệnh đề số ô, bổ sung mốc mở từng tộc từ `quote`, và ghi chi phí đi bước ở mức số đã thấy chưa rõ đơn vị; hoặc nếu không sửa thì loại mệnh đề số ô khỏi tích hợp và ghi rõ lý do trong review.
- **P2 — thuật ngữ thăng cấp/thăng bậc chưa thống nhất giữa dòng 2 và 3:** dòng 2 gọi tiêu hao pháp khí cùng loại hoặc Vàng trực tiếp là thăng bậc, dòng 3 gọi lên pháp khí cao hơn một phẩm chất tốn Vàng cũng là thăng bậc; hai mô tả có thể là hai thao tác khác nhau bị trợ giúp dùng lẫn tên. Không hợp nhất thành một cơ chế khi tích hợp; phí từng phẩm chất còn thiếu đã ghi trong `remaining`.
- **P2 — dòng 4 và 6 còn cụm chữ hỏng/chưa rõ:** dòng 4 câu chú ý về pháp khí đang mặc bị cắt/garbled, mệnh đề không thăng bậc hay đổi được là cách đọc hợp lý nhưng chưa phải chữ sạch; dòng 6 cụm cuối về nhân vật mới và tướng chưa rõ nghĩa, `finding` lặp lại nguyên cụm là đúng kỷ luật, không tự diễn giải. Dòng 7 bỏ điều kiện đã thu thập Huyết Kế mới nhận được và điểm thưởng từng mốc khỏi `finding` — lấy từ `quote` khi tích hợp.
- **P1 — độ phủ thừa kế/hao hụt:** QUEUE hỏi điều kiện đột phá, hao hụt, chỉ số cộng và cơ chế thừa kế; báo cáo trả lời điều kiện chuyển sinh và đổi đạo cụ thành EXP, nhưng hao hụt thuộc tính khi chuyển sinh và tỉ lệ truyền thừa tiềm năng chưa có chữ trực tiếp (đã ghi trong `remaining`), F062 mới là sự kiện Gia Tộc theo đợt 27–31/12/2026 chứ chưa phải cơ chế Gia Tộc/Chakra thường trực. Duyệt các dòng đã thấy không đồng nghĩa đóng trọn M25; tích hợp F040/F046/F062 phải kèm các khoảng trống này.

## PR #34 — M23 (F027/F030/F034/F037): `accepted` 8/8 giữ nguyên, kèm P2 diễn giải

- Dòng 2, 4, 5, 8 khớp số và điều kiện: Cây Thế Giới mở 2CS 20 cấp, Mưa/Tưới tốn Vàng không dùng Lễ Kim, mỗi 10 cấp cây một Lễ Bao không lặp; ảo hóa cánh yêu cầu bậc/sao, vĩnh viễn, thuộc tính toàn đội hiệu quả cả PvE và PvP, bạo kích tu luyện Vàng x2/x5; Động Hóa Vũ mở theo ba mốc cấp/chuyển sinh; điểm Hư 3 cần lượng điểm Áo Nghĩa/Thức Tỉnh và hạn chế cấp tu luyện Chakra như `quote`.
- **P2 — dòng 1 ba mức cộng Exp chưa gắn nguồn:** `quote` liệt kê ba phần trăm cộng Exp tham ngộ, một mức gắn nhãn VIP, hai mức còn lại không rõ nguồn; không cộng dồn ba mức và không gán nguồn khi tích hợp. Số Exp/năng lượng mỗi phút trong `quote` phụ thuộc cấp cây hiện tại (xem mục quyền riêng tư), `finding` bỏ số là đúng.
- **P2 — dòng 3, 6 số phụ thuộc trạng thái hiện tại:** phần trăm cánh ở dòng 3 là giá trị tại trạng thái đã đầy cấp, thuộc tính dòng 6 là giá trị cấp sau; cả hai không phải bảng gốc theo cấp. `finding` bỏ số là đúng; tích hợp không dùng hai dòng này làm công thức theo cấp. Dòng 6 cũng bỏ tên dạng Thần Mộc trong `quote`.
- **P2 — dòng 4, 7, 8 cụm chưa rõ:** quan hệ Bạc tăng cấp Exp mỗi ngày với Lông Vũ Ngũ Sắc thay thế tu luyện Vàng ở dòng 4 chưa hoàn toàn rõ chữ; dòng 7 chủ thể của hai cụm "kiếm được" (điểm hay vật phẩm) chưa rõ, `finding` gán cho điểm là cách đọc; dòng 8 mức tăng tỉ lệ thể lực không có đơn vị phần trăm trong `quote`, không tự thêm `%`.
- **P2 — độ phủ còn thiếu ngoài `remaining`:** giới hạn cấp và chi phí Mưa/Tưới, chi phí cường hóa cánh từng sao, chương Áo Nghĩa sau Hư sách đã ghi thiếu — đúng; nhưng giới hạn cấp Thần Mộc và các nhánh/tầng Áo Nghĩa ngoài Hư sách chưa được liệt kê. Không diễn đạt `accepted` 8/8 thành đóng trọn M23.

## PR #35 — M13 (F048/F105): `accepted` 3/4 đúng, dòng 4 blocked giữ nguyên

- Dòng 2 khớp `quote ↔ finding`: mở cấp 24, tối đa 100 lần khiêu chiến mỗi ngày, đóng băng 5 phút sau mỗi lần và xóa bằng Vàng, giãn cách hạng của 10 đối thủ theo ba vùng hạng. Dòng 4 `blocked` cho F105 là đúng kỷ luật: không có nhãn chiến báo/thứ tự ra đòn trong phần đã đọc, không mở danh sách đối thủ hay phát lại trận; `remaining` ghi rõ phần thiếu.
- **P1 — mâu thuẫn bề mặt giữa dòng 1 và dòng 2 về CD:** dòng 1 ghi đấu trường vĩnh viễn không thời gian CD, dòng 2 ghi đóng băng 5 phút sau mỗi lần khiêu chiến. Hai câu có thể nói hai cơ chế khác nhau (CD vào đấu trường so với đóng băng khiêu chiến) nhưng báo cáo chưa phân biệt; tích hợp phải giữ cả hai kèm vị trí nguồn, không chốt thành "Đấu Trường không có CD" tuyệt đối.
- **P2 — dòng 3 quote có chữ hỏng:** đoạn trợ giúp về đổi hạng chứa cụm ký tự hỏng/không đọc sạch; `finding` khôi phục thành người thắng lấy hạng cũ của người bị thách đấu và người thua giảm một hạng là cách đọc khớp phần chữ còn lại và review, nhưng không coi `quote` này là nguyên văn sạch. Mệnh đề thưởng chốt 19:30 theo hạng ngày hôm trước rõ chữ và dùng được; dòng 1 bỏ các dải hạng xem trước khỏi `finding`, lấy từ `quote` khi cần.

## Đối chiếu 4 tầng nguồn (`research-inbox/README.md`)

| Cụm | Nhãn nguồn | Nhận định QA |
|---|---|---|
| M22 F022/F024/F025/F029 (PR #31) | `client_seen` | 13/13 dòng giữ nguyên; P1 độ phủ Linh Chú/tab Thần Khí, P2 finding vượt nhãn dòng 3/4/6 |
| M24 F032/F041/F044 (PR #32) | `client_seen` | Duyệt 7/9 đúng; dòng 1/3 loại vì trạng thái tài khoản; P1 phân biệt ba hệ chưa trọn |
| M25 F040/F046/F062 (PR #33, đang mở) | `client_seen` | Sửa kỹ thuật đạt, check xanh; sửa finding dòng 8 trước merge; P1 hao hụt/thừa kế còn trống |
| M23 F027/F030/F034/F037 (PR #34) | `client_seen` | 8/8 dòng giữ nguyên; P2 số phụ thuộc trạng thái, nguồn cộng Exp chưa gắn |
| M13 F048/F105 (PR #35) | `client_seen` | Duyệt 3/4 đúng; giữ cả hai mệnh đề CD/đóng băng; F105 blocked đúng |
| Web chính thức / ảnh chính thức / cộng đồng | không xuất hiện trong năm báo cáo | Không nâng nhãn, không dùng nguồn ngoài lấp khoảng trống client; mọi khoảng trống ở trên chờ lượt client bổ sung hoặc giữ nguyên chưa biết |

## Tổng kết QA D013

| PR | Verdict QA đề nghị | Việc còn lại |
|---|---|---|
| #31 M22 (đã merge) | `accepted` 13/13 giữ nguyên | P1: Linh Chú chưa có dòng, Thần Chú/Cường Hóa mới mức nhãn, tab Thần Khí còn lại; P2: finding vượt nhãn dòng 3/4/6, số mảnh hợp thành và mục trợ giúp thiếu chưa ghi |
| #32 M24 (đã merge) | `accepted` 7/9 giữ nguyên, loại dòng 1/3 | P1: trạng thái tài khoản dòng 1/3 đã loại đúng, phân biệt ba hệ/chủ động-bị động chưa trọn; P2: dòng 2 rơi số, dòng 6/8 trạng thái hiện tại không tích hợp |
| #33 M25 (đang mở) | Duyệt được sau khi sửa finding dòng 8 trên chính nhánh PR | P1: bỏ mệnh đề số ô Chakra không có trong quote, bổ sung mốc mở tộc, đơn vị chi phí bước chưa rõ; hao hụt/thừa kế còn trống; P2: lẫn thuật ngữ thăng cấp/thăng bậc |
| #34 M23 (đã merge) | `accepted` 8/8 giữ nguyên | P2: ba mức cộng Exp chưa gắn nguồn, số cánh/Thần Mộc phụ thuộc trạng thái, giới hạn cấp Thần Mộc chưa liệt kê thiếu |
| #35 M13 (đã merge) | `accepted` 3/4 giữ nguyên, F105 blocked | P1: giữ cả hai mệnh đề không CD và đóng băng 5 phút kèm nguồn; P2: quote dòng 3 có chữ hỏng |
| Cả cụm | 0 P0; cấu trúc và dòng môi trường đạt cả năm; `muse.py check` xanh cả năm | Không diễn đạt các `accepted` thành đóng trọn từng mã M; khoảng trống độ phủ ở trên là đầu việc lượt bổ sung, không lấp bằng suy luận |

Báo cáo này không chạm client game, không mở lại game, không tự merge và không sửa `main`, `reports/`, `reviews/`, `DISPATCH.md`, `QUEUE.md` hay `tools/`.
