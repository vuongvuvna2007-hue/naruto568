# Community mechanics gaps batch 2 — 2026-12-30

## Phạm vi và chuẩn bằng chứng

- Worker: `mechanics-researcher`, đợt `D004-20261230-1820`. Không chạm client, không đăng nhập game.
- Chỉ nguồn cộng đồng công khai; mọi claim gắn nhãn `community_unverified_on_client`, đều là `guide_assertion`, không claim nào là thử nghiệm trực tiếp.
- Trang chính thức `naruto.568play.vn` xuất hiện rất nhiều trong kết quả tìm kiếm nhưng **không** được lập thành claim ở báo cáo này (thuộc worker `web-archaeologist` với nhãn `official_web_text`); inventory chỉ ghi số lượng/lý do loại, không trích nội dung chính thức làm bằng chứng.
- Không trùng claim batch1 (`community-mechanics-20261230`, CM-001..CM-009): batch2 chỉ thêm quy tắc ghép ngọc lịch sử, nguyên tắc tốc độ cao đánh trước, tương tác né/nộ lịch sử và cấu trúc Cấm Thuật 2016 từ URL blog thứ hai.
- **Cảnh báo đồng nhất phiên bản:** nguồn Scribd viết về **Ultimate Naruto** (bản Anh ngữ, ngọc cấp 1–12, Ibiki ghép/khảm ngọc, nộ/fury, hàng vanguard/assaulter/support) và blog Cấm Thuật là nội dung cập nhật 13/01/2016. Chưa chứng minh cơ chế trùng client 568Play 2026; chỉ dùng làm câu hỏi đối chiếu trên client, không dùng để quyết định chi tài nguyên, không ngoại suy số.
- Ngày đăng/tác giả cá nhân của cả hai nguồn đã mở không hiển thị trong bản text tiếp cận được nên `published_at: null`; không dùng ngày cập nhật trong nội dung thay ngày đăng.
- Video: 0 video dùng được, không bịa timestamp `mm:ss`.

## Tóm tắt theo 3 khoảng trống

| Khoảng trống | Claim mới | Kết luận |
|---|---:|---|
| 1. Chi phí Ngọc 13–17, 2025 vs 2026 | 1 (CG2-001) | Chỉ có quy tắc ghép lịch sử 2 viên cùng cấp/cùng loại → +1 cấp, trần cấp 12 thời bài viết. Không có chi phí 13–17, không có cặp 2025/2026. |
| 2. Thứ tự Tốc độ/hàng & ưu tiên hiệu ứng | 2 (CG2-002, CG2-003) | Có nguyên tắc lịch sử tốc độ cao đánh trước và né → người tấn công không nhận nộ. Hàng, phá hòa và ưu tiên Miễn dịch/Siêu Né/Né Tức Thì/Thiên Thủ/Tử Vong Chủng/Hồi sinh vẫn trống ở nguồn cộng đồng. |
| 3. Bảo lưu/xóa vật phẩm sự kiện ≥2 đợt & tỷ lệ truyền thừa Cấm Thuật | 1 (CG2-004, chỉ phần Cấm Thuật) | Bảo lưu sự kiện: 0 claim cộng đồng. Cấm Thuật: bổ sung cấu trúc 5 loại/bậc 2016, tỷ lệ truyền thừa vẫn không có số. |

Tổng: **4 claim mới**, **2 nguồn mở toàn văn**, **20 truy vấn**, **159 kết quả đã xem** (tính theo số kết quả mỗi truy vấn trả về trong inventory; kết quả trùng giữa các truy vấn được tính lặp theo từng truy vấn).

## Claim chi tiết

### CG2-001 — gem_synthesis_rule_historical

- Claim: Một hướng dẫn cộng đồng cho Ultimate Naruto mô tả ghép ngọc tại Ibiki: hai viên cùng cấp và cùng loại hợp thành một viên cấp cao hơn một bậc (ví dụ 2 viên cấp 2 thành cấp 3), và thời điểm bài viết ngọc có cấp 1-12. Nguồn không nêu cấp 13-17, phí tiền, tỷ lệ thành công hay vật liệu phụ, nên chưa trả lời được đường cong chi phí Ngọc 13-17 và không có cặp nguồn 2025 vs 2026 để đối chiếu.
- Quote: “Jades have levels too (1-12); By using the Synth function tab with Ibiki you can fuse the two lv. 2's and create a level 3 Jade! The same method works with any level Jades as long as they are the same level and type.”
- Nguồn: Scribd document 'Jade Strategy Guide' (không hiển thị tác giả cá nhân/ngày đăng trong bản text đã mở) — https://www.scribd.com/document/321463563/Jade-Strategy-Guide (truy cập 2026-12-30, ngày đăng: không hiển thị)
- Nhãn: `community_unverified_on_client` / `guide_assertion`
- Câu hỏi kiểm chứng client: M07/F108: Ghép ngọc cấp 12->13, 13->14, 14->15, 15->16, 16->17 có còn là 2 viên cùng cấp/cùng loại không; có thêm phí, Lõi Ngọc, Ngọc Thất Lạc, tỷ lệ hay điều kiện riêng cho ngọc thường Né Tránh/Đỡ Đòn và ngọc đặc biệt không? Chỉ đọc trợ giúp/xem trước, không ghép.

### CG2-002 — speed_turn_order_historical

- Claim: Cùng hướng dẫn Ultimate Naruto định nghĩa chỉ số Agility của ngọc là Speed với nguyên tắc tốc độ cao nhất đánh trước, và khuyên tăng tốc cho tướng tấn công/hỗ trợ để đi trước. Nguồn không nói hàng trước/giữa/sau có cộng/trừ thứ tự không, không nói phá hòa khi tốc độ bằng nhau, và không phân biệt PvE/PvP.
- Quote: “Agility: Speed, highest hits first; Next power up your assaulter, focus on their Weapon and Boots. This gives them the speed to go first”
- Nguồn: Scribd document 'Jade Strategy Guide' (không hiển thị tác giả cá nhân/ngày đăng trong bản text đã mở) — https://www.scribd.com/document/321463563/Jade-Strategy-Guide (truy cập 2026-12-30, ngày đăng: không hiển thị)
- Nhãn: `community_unverified_on_client` / `guide_assertion`
- Câu hỏi kiểm chứng client: M08/F038+F047: Trợ giúp Trận Hình/Nhẫn Đội có ghi thứ tự hành động do Tốc độ quyết định và người tốc độ cao nhất đi trước không; hàng có ảnh hưởng thứ tự không; tốc độ bằng nhau phá hòa thế nào?

### CG2-003 — dodge_fury_interaction_historical

- Claim: Hướng dẫn Ultimate Naruto mô tả ngọc Dodge là né toàn bộ sát thương và người tấn công không nhận nộ (fury) khi bị né; ngọc Fury chỉ tăng nộ lúc bắt đầu trận. Đây là tương tác hiệu ứng lịch sử duy nhất tìm được ở nguồn cộng đồng; nguồn không đề cập Miễn dịch, Bỏ qua khống chế, Siêu Né, Né Tức Thì, Thiên Thủ, Tử Vong Chủng hay Hồi sinh nên thứ tự ưu tiên giữa các hiệu ứng đó vẫn trống.
- Quote: “Dodge: Evade all damage (Attacker doesn't get fury); Fury: Gains more fury at the start of a match (Only the start)”
- Nguồn: Scribd document 'Jade Strategy Guide' (không hiển thị tác giả cá nhân/ngày đăng trong bản text đã mở) — https://www.scribd.com/document/321463563/Jade-Strategy-Guide (truy cập 2026-12-30, ngày đăng: không hiển thị)
- Nhãn: `community_unverified_on_client` / `guide_assertion`
- Câu hỏi kiểm chứng client: M01/F047 + M08/F047: Tooltip Né/Siêu Né/Né Tức Thì có ghi người tấn công có nhận nộ khi bị né không; ngọc/thiên phú nộ đầu trận có giới hạn chỉ lúc bắt đầu không? Chỉ đọc mô tả.

### CG2-004 — forbidden_technique_structure_2016

- Claim: Trang blog cộng đồng thứ hai (khác URL trang batch1 đã dùng cho CM-004) đăng lại nội dung cập nhật 13/01/2016 mô tả cấu trúc Cấm Thuật: nguyên liệu từ khiêu chiến Cấm Địa, hợp thành ở giao diện hợp thành, chỉ định Ninja sử dụng ở giao diện tu luyện, có 5 loại tăng 5 thuộc tính (Sinh mệnh, Tốc Độ, Vật/Huyễn Công, Vật phòng, Huyễn phòng), và học tối đa toàn bộ một bậc thì nhận hiệu quả tăng thêm. Trang này lặp lại câu truyền thừa đã có ở CM-004 và vẫn không nêu tỷ lệ/phần trăm thuộc tính người nhận được giữ.
- Quote: “Thông qua khiêu chiến Cấm Địa có thể nhận nguyên liệu chế tạo Cấm Thuật; Tổng cộng có 5 loại Cấm Thuật có thể tu luyện, phân biệt tăng tương ứng 5 loại thuộc tính (Sinh mệnh, Tốc Độ, Vật/Huyễn Công, Vật phòng, Huyễn phòng); Sau khi 1 loại Cấm Thuật một bậc toàn bộ học tối đa, nhận hiệu giả tăng thêm.”
- Nguồn: Game Naruto Online (blogspot, không hiển thị tác giả cá nhân/ngày đăng trong bản text đã mở; nội dung ghi thời gian cập nhật 15h ngày 13/01/2016) — https://game-narutoonline.blogspot.com/2016/01/he-lo-sieu-update-thang-1-bat-mon-on.html (truy cập 2026-12-30, ngày đăng: không hiển thị)
- Nhãn: `community_unverified_on_client` / `guide_assertion`
- Câu hỏi kiểm chứng client: M20/F023: Giao diện/trợ giúp Cấm Thuật hiện còn 5 loại thuộc tính và mốc học tối đa một bậc không; màn xem trước truyền thừa có ghi tỷ lệ thuộc tính chuyển sang, phí và điều kiện hai phía không? Chỉ xem trước, không xác nhận.

## Inventory truy vấn đầy đủ (20 truy vấn, truy cập 2026-12-30, nền tảng: web search)

| ID | Khoảng | Query nguyên văn | Kết quả xem | Dùng/loại và lý do |
|---|---|---|---:|---|
| Q01 | gap1_gems | Naruto 568 ngọc cấp 13 14 15 16 17 chi phí ghép hợp thành | 13 | Loại: 2GAME/Kenhtingame trùng CM-005; còn lại trang chính thức 568play (không thuộc worker cộng đồng) và War Of Shinobi khác game. Không claim mới. |
| Q02 | gap1_gems | "Ngọc cấp 13" Naruto 568 Né Tránh Đỡ Đòn | 8 | Loại: truyện/tranh Naruto, Heyshell Chiến Thần Tam Quốc khác game, fanpage chính thức. Không claim. |
| Q03 | gap1_gems | Naruto 568Play Ibiki ngọc hợp thành nâng cấp ngọc | 6 | Loại: 2GAME trùng batch1, Naruto Mobile khác game, fanpage/trang chính thức. Không claim. |
| Q04 | gap1_gems | Naruto 568 ngọc 2025 2026 hướng dẫn ghép ngọc cấp cao | 6 | Dùng 1: Scribd Jade Strategy Guide (Ultimate Naruto) -> CG2-001/CG2-002/CG2-003. Loại: Facebook game khác, Naruto Mobile, trang chính thức. |
| Q05 | gap2_speed_effects | Naruto 568 tốc độ thứ tự hành động hàng trước giữa sau trận hình | 5 | Loại: Naruto Blazing khác game; 4 kết quả còn lại trang chính thức (snippet không lập claim cộng đồng). Không claim từ query này. |
| Q06 | gap2_speed_effects | "Naruto 568" "Tốc độ" ra đòn trước hiệp chiến đấu | 3 | Loại: cả 3 trang chính thức. Không claim cộng đồng. |
| Q07 | gap2_speed_effects | Naruto 568 Miễn dịch Bỏ qua khống chế Siêu Né Né Tức Thì Thiên Thủ Tử Vong Chủng Hồi sinh | 4 | Loại: cả 4 trang chính thức. Không claim cộng đồng; ưu tiên hiệu ứng vẫn remaining. |
| Q08 | gap3_inheritance | Naruto 568 truyền thừa Cấm Thuật tỷ lệ thuộc tính hao hụt | 3 | Loại: lore manga/anime, không phải cơ chế game 568. Không claim. |
| Q09 | gap3_inheritance | "Cấm Thuật có thể truyền thừa" Naruto 568 | 6 | Dùng 1: blogspot trang Hé lộ (URL khác trang batch1) -> CG2-004; trang Nội dung trùng CM-004. Loại: lore/anime còn lại. |
| Q10 | gap3_event_retention | Naruto 568 Kẹo Đập Trứng bảo lưu bị xóa hết sự kiện Huy Chương | 11 | Loại: cả 11 trang chính thức. Không claim cộng đồng về Kẹo/Huy Chương. |
| Q11 | gap3_event_retention | Naruto 568 vật phẩm sự kiện hết đợt bị xóa bảo lưu vòng quay lượt chưa dùng | 6 | Loại: cả 6 trang chính thức. Không claim cộng đồng. |
| Q12 | gap3_event_retention | Naruto 568 điểm Hoan Lạc Tầm Bảo bảo lưu xóa hết đợt | 9 | Loại: cả 9 trang chính thức. Không claim cộng đồng. |
| Q13 | gap1_gems | youtube Naruto 568 ngọc cấp 14 15 ghép ngọc hướng dẫn | 7 | Dùng: Scribd (trùng Q04) xác nhận lại CG2-001. Loại: KisuGame trùng batch1, XemGame thông cáo cũ không có chi phí ngọc, game khác, trang chính thức. 0 video dùng được. |
| Q14 | gap3_inheritance | youtube Naruto 568 truyền thừa cấm thuật | 7 | Loại: manga/anime/lore, 0 video cơ chế game. Không claim, không timestamp. |
| Q15 | gap1_gems | "Ultimate Naruto" jade synthesize Ibiki level 12 guide | 13 | Dùng: Scribd trùng Q04/Q13. Loại: Naruto Mobile, trang giới thiệu game, Minecraft modpack, Facebook game khác. |
| Q16 | gap2_speed_effects | Naruto 568 diễn đàn hướng dẫn ngọc tốc độ trận hình | 8 | Loại: fanpage chính thức, Naruto Blazing/Mobile/Konoha Legend khác game, lore. Không claim; không trích dữ liệu cá nhân trong kết quả Facebook. |
| Q17 | gap2_speed_effects | "Ultimate Naruto" agility speed highest hits first vanguard assault support formation | 11 | Dùng: Scribd trùng, xác nhận CG2-002. Loại: wiki tướng đơn lẻ không nói thứ tự, trang giới thiệu, game khác. |
| Q18 | gap3_inheritance | "Ultimate Naruto" forbidden technique inheritance transfer attributes | 7 | Loại: lore/anime/roleplay, không có cơ chế truyền thừa game. Không claim. |
| Q19 | gap3_event_retention | Naruto 568 "sau khi event kết thúc" xóa điểm cộng đồng hướng dẫn | 14 | Loại: cả 14 trang chính thức. Không claim cộng đồng; mẫu số cho thấy nguồn cộng đồng về bảo lưu gần như vắng trong chỉ mục. |
| Q20 | gap1_gems | "Ngọc Thất Lạc" Naruto 568 ghép nâng cấp cấp | 12 | Loại: trang/fanpage chính thức và 2 game lậu/tương tự khác (Lục Đạo/Tốc Chiến) không chứng minh cùng phiên bản. Không claim. |

Nguồn mở toàn văn ngoài trang kết quả tìm kiếm: Scribd Jade Strategy Guide và blogspot trang Hé lộ siêu update tháng 1 (URL ở từng claim). Không mở trang chính thức để lập claim; không chạy code/script từ nguồn ngoài.

## Remaining / chưa xác minh

- Gap1: Chưa có nguồn cộng đồng nào cho chi phí từng cấp Ngọc 13, 14, 15, 16, 17 (nguyên liệu, số lượng, phí, tỷ lệ, bảo lưu khi ghép) và không có cặp nguồn 2025 vs 2026 cùng mô tả một mốc để đối chiếu thay đổi. CG2-001 chỉ là quy tắc ghép lịch sử tới cấp 12.
- Gap2: Chưa có nguồn cộng đồng về ảnh hưởng hàng trước/giữa/sau tới thứ tự hành động, phá hòa tốc độ, tích/tiêu nộ đầy đủ, hay thứ tự ưu tiên Miễn dịch/Bỏ qua khống chế/Siêu Né/Né Tức Thì/Thiên Thủ/Tử Vong Chủng/Hồi sinh. Kết quả đúng game cho các từ khóa này đều là trang chính thức nên worker này không lập claim.
- Gap3a: 0 claim cộng đồng về bảo lưu/xóa vật phẩm sự kiện qua ít nhất 2 đợt (Kẹo/Huy Chương Đập Trứng, lượt Vòng Quay, điểm Hoan Lạc Tầm Bảo, Tinh hồn Ngũ Ảnh, điểm Gia Tộc). 20 truy vấn cho thấy chỉ mục gần như chỉ trả trang chính thức cho chủ đề này; việc trả lời thuộc web-archaeologist (official_web_text) hoặc client-auditor (client_seen), không suy từ im lặng.
- Gap3b: Tỷ lệ truyền thừa Cấm Thuật vẫn chưa có số ở bất kỳ nguồn cộng đồng nào đã mở; CG2-004 bổ sung cấu trúc 2016 nhưng không có tỷ lệ.
- Video: 0 video dùng được trong 20 truy vấn (Q13/Q14 không trả video cơ chế đúng game có thể gắn mm:ss); không bịa timestamp.
- Nhóm Facebook người chơi kín/không lập chỉ mục vẫn chưa tiếp cận được; kết quả Facebook thấy được chủ yếu fanpage chính thức hoặc game khác và không trích dữ liệu cá nhân.

## Kiểm tra riêng tư

Báo cáo không chứa tên người chơi, bang hội, máy chủ/ID cá nhân, số dư, đội hình cá nhân, ảnh client, log, token hay email. Kết quả Facebook có dữ liệu cá nhân trong snippet đã bị loại và không trích vào đây.
