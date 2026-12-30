# QA cross-check D008 — phản biện đối kháng PR #23 (M08), PR #24 (M09), PR #25 (M10) (30/12/2026)

Worker `qa-verifier`, đợt `D008-20261230-2025`. Không chạm client game, không đăng nhập game, không chạy mã lấy từ repo/PR (kiểm cấu trúc JSON bằng script tự viết tương đương `tools/muse.py check` trên nội dung JSON tải về; `tools/muse.py` trên `main` chỉ đọc text). Mọi khẳng định cơ chế dưới đây đều là `client_seen` dẫn từ `reports/<run>.json` đã merge; lượt QA này không thêm nguồn web/cộng đồng mới.

## Phạm vi và mốc kiểm

- Coordinator đã xác minh commit mới nhất sửa `DISPATCH.md` trên `main` là `f5a18caeb63b046784d4512a60d885bcf0c79602`, author `vuongnguyen16` (thuộc danh sách tin cậy), `campaign_status: ACTIVE`, `dispatch_id: D008-20261230-2025`. QA kiểm lại độc lập trước khi nộp: PR `state=open` trống, chưa có `research-inbox/qa-crosscheck-d008-20261230.md` trên `main`, nên không trùng việc.
- Đã đọc trên `main`: `AGENTS.md`, `START.md`, `DISPATCH.md`, `QUEUE.md`, `research-inbox/README.md`, `tools/muse.py` (text), ba skill trong `skills/` (`client-audit`, `deep-research`, `verification-before-completion`), báo cáo + review M08/M09/M10, và báo cáo + review M07 để đối chiếu F042 vs F107.
- PR #23/#24/#25 đều đã merge, mỗi PR đúng 1 tệp báo cáo mới: M08 `13` dòng `0 blocked` (`accepted 13/13`), M09 `13` dòng `0 blocked` (`accepted 13/13`), M10 `7` dòng `2 blocked` (`again 5/7`).

## Kiểm cấu trúc (script tự viết tương đương `muse.py check`)

- Cả ba báo cáo đúng trường gốc `run/read_only/privacy_checked/observations/remaining`, `read_only` và `privacy_checked` đều `true`, không trùng khóa JSON, dưới trần 64 KiB (M08 5.659 byte; M09 7.666 byte; M10 3.584 byte), số dòng trong trần 40.
- Mọi dòng đủ 6 trường `feature/at/path/kind/quote/finding`; `feature` đúng phạm vi `QUEUE.md` (M08: F038/F047; M09: F039/F042; M10: F031/F033/F016); dòng `seen` có quote không rỗng, không chứa chuỗi chưa tải (`tttt`, `x/9999`); dòng `blocked` của M10 (dòng 6–7) có quote rỗng và `remaining` không rỗng.
- Mốc giờ đều dạng ISO 8601 `+07:00` và nằm trong cửa sổ 45 phút kể từ giờ run; độ dài `path`/`quote`/`finding`/`remaining` trong giới hạn của `muse.py`.
- Kết quả script tự viết: M08 `OK 13 rows, 0 blocked`; M09 `OK 13 rows, 0 blocked`; M10 `OK 7 rows, 2 blocked`. Review tương ứng cũng hợp lệ về cấu trúc: `accepted_rows` chỉ trỏ dòng `seen`, không trùng chỉ số.
- Lưu ý nhỏ: thân PR #23/#24/#25 ghi `check.py OK …` thay vì tên công cụ trong repo `tools/muse.py`; không ảnh hưởng nội dung, nhưng lần sau nên ghi đúng tên để reviewer tra được.

## Quyền riêng tư (rà 100% quote/finding/path/remaining)

- **Sạch ở cả ba báo cáo:** không nickname, không tên/mã máy chủ cá nhân, không email, không token/cookie/URL phiên, không ảnh, không số dư, không đội hình/chỉ số tài khoản, không tên người chơi ở bảng xếp hạng. Quét mẫu rủi ro tương đương `RISK` của `muse.py` trên mọi trường: sạch. Không mẫu tử số/mẫu số bộ đếm cá nhân dạng `x/y` nào trong M08/M09/M10.
- Các con số còn lại trong quote đều là chính sách/giá niêm yết công khai trong UI, không phải dữ liệu cá nhân: M08 cấp 4 mở Trận hình, hàng +15%, Truyền thừa exp 10%/20%; M09 cấp 75 mở Giám định, Tẩy luyện Đặc biệt 5 Vàng, trang bị đỏ cấp 50, đá bảo hộ 100%; M10 mốc tham dự 1–5 lần, Mảnh Tà Ác cấp sử dụng 90, Giá bán 1000.
- M10 dòng 2 xử lý đúng: quote chỉ chép nhãn `Thời gian khiêu chiến còn | Lần k.chiến hôm nay` mà không chép giá trị đồng hồ/bộ đếm của tài khoản; `remaining` khai đã bỏ qua bảng xếp hạng bên phải và không ghi tên người chơi.
- M09 `remaining` khai rõ không rê tooltip từng vật phẩm để tránh ghi số lượng cá nhân — đúng kỷ luật, đổi lại nguồn/hạn/khóa từng vật phẩm vẫn là khoảng trống đã khai.
- **P2 (sát quyền riêng tư, không phải rò rỉ định danh):** M08 dòng 1 quote chứa trạng thái `Tướng lên trận đã max` và dòng 12 có `path` vào Kabuto Snake trong Nhẫn Đội. Quote không khẳng định sở hữu và finding không suy ra đội hình, nhưng khâu tích hợp kiến thức không được diễn đạt hai dòng này thành “tài khoản có/đã xếp đủ tướng”. Lần sau nên lược cụm trạng thái tài khoản khỏi quote khi nó không phục vụ cơ chế.

## Dòng môi trường trong `remaining`

- **Không đạt ở cả ba báo cáo (P1 quy trình lặp lại):** không báo cáo nào trong M08/M09/M10 có dòng môi trường `Basilisk + Flash NPAPI 32.0.0.371` trong `remaining`, dù DISPATCH D008 nhắc bắt buộc và review M08/M09 đều đã nhắc giữ dòng này. Đối chiếu: M07 có đủ dòng môi trường trong `remaining`.
- Hệ quả: từ chính tệp JSON đã merge, reviewer không kiểm chứng được môi trường quan sát/dấu tiếng Việt của ba lượt này; chỉ suy được từ ngữ cảnh đợt. Không sửa ngược báo cáo lịch sử; yêu cầu lượt client bổ sung M07/M10 và mọi run sau ghi đúng một dòng môi trường trong `remaining`.

## PR #23 — M08 (F038/F047): verdict `accepted` đứng vững, kèm P2

- Quote đỡ được finding ở cả 13 dòng; không finding nào khẳng định vượt quote. Hàng Sau +15% Tốc Độ, Giữa/Trước +15% Tỉ lệ Sát thương, 5 ô đánh số 1–5, Truyền thừa exp hai mức 10%/20% kèm giới hạn không đổi cấp bên bị truyền và chỉ truyền EXP sau chiêu mộ, 6 dòng Huyết kế giới hạn, Kabuto Snake SSS/Hàng cuối và bảng Thuộc tính tách PVE/PVP đều có chữ gốc trong quote.
- **P2 — finding làm rơi số:** dòng 3–5 finding chỉ nói “tăng” mà bỏ 15%; dòng 8 bỏ 10%/20%. Số vẫn nằm trong quote và review đã chốt đúng số, nên không sai, nhưng ai chỉ đọc finding sẽ mất thông số. Tích hợp kiến thức phải lấy số từ quote, không lấy từ finding.
- **P2 — cần xác minh lại khi có phiên:** quote dòng 4 (Giữa) và dòng 5 (Trước) giống hệt nhau ngoài nhãn hàng (cùng +15% Tỉ lệ Sát thương). Có thể đúng nguyên trạng UI, nhưng đây là điểm dễ chép nhầm tooltip nhất của M08; lượt client sau nên rê lại hai nhãn này một lần để xác nhận độc lập, không tự sửa số hiện tại.
- `remaining` trung thực: thứ tự ra đòn/phá hòa chưa có chữ trực tiếp, điều kiện chuyển sinh chưa mở được bảng, tab PVP chưa mở, phí Truyền thừa exp theo cặp chưa đọc. Kiểm kê trong `remaining` chưa liệt kê Huyết kế giới hạn/Kabuto Snake dù đã có dòng quan sát — thiếu kiểm kê, không phải thiếu bằng chứng.

## PR #24 — M09 (F039/F042): verdict `accepted` đứng vững, trừ một mệnh đề cần treo (P1)

- F039: bản đồ 7 nhóm Túi đồ (Đạo cụ, Trang bị, Nguyên liệu, Ngọc, Pháp khí, Trang sức, Kho tạm) và trợ giúp Kho tạm (đầy túi thì vào Kho tạm, để quá thời gian sẽ biến mất; nút Mở rộng/Vào túi hết) có quote đỡ. F042: đủ 6 tab Cường hóa và các quy tắc chính có quote đỡ (xem mục F042 vs F107).
- **P1 — mệnh đề Đục lỗ bị finding/review thêm quan hệ “hoặc”:** quote dòng 12 ghi `Trang bị đỏ cấp 50 trở lên trang bị đúc thần mới có thể đục lỗ.` Câu gốc thiếu dấu câu nên chưa rõ điều kiện là “trang bị đỏ cấp 50+ **hoặc** trang bị đúc thần” hay một điều kiện gộp. Finding dòng 12 và review M09 đều chốt dạng “hoặc”. Tới khi client-auditor đọc lại dòng này (kèm dấu câu/vị trí ngắt dòng trên UI) trong lượt bổ sung, không tích hợp mệnh đề này vào kiến thức như điều kiện đã xác minh; phần còn lại của dòng 12 (tốn Đá + Bạc, lỗ đã đục giữ khi đúc thần) có quote rõ và dùng được.
- **P2 — căng thẳng nội bộ F039 chưa giải thích:** quote dòng 1 có tab Pháp khí riêng, nhưng quote trợ giúp dòng 2 ghi Pháp khí nhận được cho vào ô đạo cụ. Finding chỉ nói trợ giúp “phân biệt” các nhóm mà không nêu điểm này. Hai chữ gốc cùng tồn tại; không tự chọn một bên, cần lượt sau mở tab Pháp khí/Đạo cụ để phân biệt nhãn tab với nơi chứa.
- **P2 — finding làm rơi số/mốc:** dòng 5 bỏ `Cường hóa vĩnh viễn không thời gian CD`; dòng 7 bỏ mốc cấp 75 (finding chỉ nói “sau cấp nhân vật”); dòng 9 bỏ 5 Vàng; dòng 12 bỏ cấp 50; dòng 13 đổi 100% thành “mức tối đa”. Số/mốc vẫn có trong quote và review, nhưng finding một mình không đủ để tích hợp.
- **P2 — kiểm kê `remaining` nói quá:** `remaining` ghi đã mở “Túi đồ các nhóm …” trong khi quan sát chỉ có màn Túi đồ chính, trợ giúp và Kho tạm; chưa có dòng mở riêng từng tab Đạo cụ/Trang bị/Nguyên liệu/Ngọc/Pháp khí/Trang sức. Đọc đúng là đã lập bản đồ nhãn nhóm, chưa khảo sát nội dung từng tab.
- `remaining` còn lại trung thực: tooltip từng vật phẩm (nguồn/hạn/khóa), phí mốc kế của Cường hóa/Tẩy luyện thường/Đục lỗ/Giám định và lượng giảm cấp khi kế thừa đều chưa có số trực tiếp.

## PR #25 — M10 (F031/F033/F016): verdict `again 5/7` đúng

- 5 dòng F031 được duyệt đều có quote đỡ: chỉ lên trận Ninja trong `Ninja đề cử hôm nay` xếp Trước/Giữa/Sau; bảng có nhãn thời gian còn lại và số lần trong ngày (không chép giá trị cá nhân); Thưởng mỗi ngày theo mốc tham dự 1–5 lần; Ngân lượng và Mảnh Tà Ác (cấp sử dụng 90, dùng đổi đạo cụ hiếm trong Shop của hoạt động) là thưởng nhìn thấy được.
- **P2 — finding làm rơi số:** dòng 4 bỏ `Giá bán: 1000`, dòng 5 bỏ cấp sử dụng 90 và Giá bán 1000. Quote giữ đủ; tích hợp phải đọc quote.
- Dòng 6–7 `blocked` đúng quy cách: quote rỗng, finding ghi mất phiên do máy khởi động lại lúc 20:05:50 và không dựng lại phiên lần hai; review loại hai dòng này là đúng. Không có bằng chứng nào về F033/F016 trong báo cáo và báo cáo không bịa thay.
- `remaining` trung thực: giờ mở theo ngày/đăng ký/xử lý ngoài giờ của F031 chưa đọc, Shop Đổi và Thưởng Hạng F031 chưa mở, F033/F016 chưa mở. Đây là phần chờ phiên game do chủ tài khoản mở lại; QA không chạm client để lấp.

## Nhất quán F042 (M09) vs F107 (M07)

- **Kết luận: nhất quán, không mâu thuẫn cơ chế.** Cùng một bảng Cường hóa sáu tab theo cùng thứ tự (Cường hóa, Tẩy luyện, Truyền thừa, Đúc nhẫn cụ, Đục lỗ, Giám định) nhìn từ hai lối vào khác nhau: F107 qua `Làng Lá → Thợ Than → Rèn đúc`, F042 qua `Thanh dưới → Trang Bị → Cường hóa`. Hai lối vào cùng tồn tại là dữ kiện đường dẫn, không phải hai hệ thống khác nhau.
- Trợ giúp khớp gần như nguyên văn giữa hai lượt: cấp cường hóa không quá cấp nhân vật; kế thừa chuyển cấp cường hóa nhưng giảm cấp nhất định và chuyển được Ngọc đã khảm; Tẩy luyện thường tốn Bạc cho 2 thuộc tính ngẫu nhiên, định hướng đổi số liệu trong thuộc tính cố định; Giám định mở sau cấp 75; thuộc tính giám định lớn hơn khi phẩm chất/cấp cường hóa cao hơn; đúc thần giữ cấp giám định, truyền thừa không chuyển cấp giám định.
- Tab Truyền thừa khớp cả ba luật (chuyển cấp từ cũ sang mới; cấp trang bị phụ không cao hơn trang bị chính; chuyển được ngọc khảm). Tab Đúc khớp nguồn nguyên liệu (đi ải, phó bản, mở rương nguyên liệu), tốn phí và Vàng bù; M09 ghi thêm nhãn `Ẩn trang bị không đủ nguyên liệu` mà M07 không chép — bổ sung, không xung đột.
- **P2 — lệch phiên âm một cụm:** M07 dòng 3 ghi `tẩy luyện cố định hướng`, M09 dòng 7 ghi `tẩy luyện có định hướng`; cả hai cùng ghi `Tẩy luyện định hướng` ở vế sau. Coi là một khái niệm, không tách thành hai loại tẩy luyện; lượt client sau đọc lại cụm này để chốt chữ gốc.
- Phần M09 có mà M07 chưa đọc (không phải mâu thuẫn): `Cường hóa vĩnh viễn không thời gian CD`, Tẩy luyện Đặc biệt 5 Vàng, điều kiện/phí Đục lỗ, Giám định tốn Đá Ấn và đá bảo hộ đưa tỉ lệ thành công cấp sau lên 100%.
- Khoảng trống chung của cả hai lượt, vẫn chưa có số: lượng giảm cấp khi kế thừa trang bị và phí mốc kế từng tab. Không suy các số này từ nhau.

## Đối chiếu nguồn

| Cụm | Nhãn nguồn | Trạng thái sau QA D008 |
|---|---|---|
| M08 F038/F047 (PR #23) | `client_seen` | `accepted 13/13` đứng vững; lấy số từ quote; xác minh lại tooltip Giữa/Trước khi có phiên |
| M09 F039/F042 (PR #24) | `client_seen` | `accepted 13/13` đứng vững trừ mệnh đề điều kiện Đục lỗ treo chờ đọc lại (P1); điểm Pháp khí tab/ô đạo cụ chưa giải thích |
| M10 F031 (PR #25 dòng 1–5) | `client_seen` | `again 5/7` đúng; Shop Đổi/Thưởng Hạng và giờ mở/đăng ký/ngoài giờ còn thiếu |
| M10 F033/F016 (PR #25 dòng 6–7) | chưa có bằng chứng client | `blocked` do mất phiên 20:05:50; chờ chủ tài khoản mở lại phiên, client-auditor không tự đăng nhập |
| M07 F107/F108 (đối chiếu) | `client_seen` | F107 nhất quán với F042; Ngọc đỡ đòn cấp 13–17 và tab Tiến hóa/Tăng sao vẫn chờ bổ sung |
| Web chính thức / ảnh chính thức / cộng đồng | không xuất hiện trong cụm PR #23–#25 | Không nâng nhãn, không dùng nguồn ngoài để lấp khoảng trống client trong lượt này |

## Tổng kết QA D008

| PR | Verdict QA | Việc còn lại |
|---|---|---|
| #23 M08 | Đạt, `accepted` giữ nguyên | P2: finding rơi 15%/10%/20%; xác minh lại tooltip Giữa vs Trước; lược trạng thái tài khoản khỏi quote lần sau |
| #24 M09 | Đạt có điều kiện treo | P1: đọc lại điều kiện Đục lỗ trước khi tích hợp dạng “hoặc”; P2: Pháp khí tab/ô, finding rơi số, kiểm kê Túi đồ nói quá |
| #25 M10 | `again` đúng | Chờ phiên game: F033, F016, Shop Đổi/Thưởng Hạng F031, giờ mở/đăng ký/ngoài giờ |
| Cả cụm | Quyền riêng tư sạch; cấu trúc JSON đạt | P1 quy trình: cả ba báo cáo thiếu dòng môi trường Basilisk + Flash NPAPI 32.0.0.371 trong `remaining` |

Phần còn thiếu chờ phiên game do chủ tài khoản mở lại (QA không tự đăng nhập, không chạm client): M07 bổ sung Ngọc đỡ đòn cấp 13–17 + tab Tiến hóa/Tăng sao; M10 bổ sung F033/F016 + Shop Đổi/Thưởng Hạng F031; kèm đọc lại điều kiện Đục lỗ (F042), cụm tẩy luyện định hướng và tooltip Giữa/Trước (F038) nếu cùng lượt client cho phép. Báo cáo này không tự merge và không sửa `main`.
