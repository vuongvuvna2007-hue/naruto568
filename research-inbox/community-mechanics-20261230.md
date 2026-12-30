# Community mechanics & formulas — 2026-12-30

## Phạm vi và chuẩn bằng chứng

- Worker: `mechanics-researcher`.
- Chỉ nghiên cứu nguồn cộng đồng công khai: diễn đàn, bài hướng dẫn/giới thiệu cộng đồng, báo game và video công khai nếu tiếp cận được.
- Không chạm client, không đăng nhập game, không quét hệ thống bài chính thức, không trích ảnh của worker khác.
- Mọi claim trong tệp JSON đều có nhãn `community_unverified_on_client`.
- Không claim nào trong lượt này đạt mức thử nghiệm trực tiếp (`direct_test`) hoặc quan sát trực tiếp (`direct_observation`); cả 9 claim đều là `guide_assertion`.
- Không tìm được video đúng game có transcript/chapter đủ rõ để gắn timestamp `mm:ss`; vì vậy không bịa timestamp.
- Ngày đăng của ba nguồn đã mở không hiển thị rõ trong bản text tiếp cận được nên JSON để `published_at: null`. Riêng blog Cấm Thuật nằm trong thư mục URL `2016/01` và nội dung nhắc thời gian cập nhật 13/01/2016; không dùng ngày cập nhật trong nội dung thay cho ngày đăng.
- Nguồn chính thức chỉ được nhắc ở mục đối chiếu mâu thuẫn sự kiện, không đưa vào JSON như claim cộng đồng.

## Tóm tắt kết quả

| Nhóm | Số claim cộng đồng | Kết luận |
|---|---:|---|
| 1. Chiến đấu PvE/PvP | 3 | Chỉ xác nhận được mô tả đánh theo lượt, một lịch PvP cũ và Thần Mộc tăng thuộc tính PvE. Chưa có công thức Tốc độ/hàng/nộ hay thứ tự ưu tiên hiệu ứng. |
| 2. Truyền thừa & đổi tướng | 1 | Chỉ có mô tả cũ về truyền thừa Cấm Thuật. 10/11 mục còn lại chưa có nguồn cộng đồng đủ rõ. |
| 3. Chi phí nâng cấp | 5 | Chỉ có mốc ra mắt/loại ngọc/cánh và nguồn nguyên liệu chung. Không có đường cong chi phí số lượng cho Ngọc 13–17 hay tám hệ được giao. |
| 4. Chu kỳ sự kiện & bảo lưu | 0 | Không tìm thấy nguồn cộng đồng đủ điều kiện về bảo lưu/reset qua đợt. |

Tổng: **9 claim**, **3 nguồn đã mở**, **0 video dùng được**.

Ba nguồn đã mở:

1. KisuGame — “Naruto 568E - Gameplay tựa game chiến thuật nhẫn giả hấp dẫn từ Funtap”: https://kisugame.com/naruto-568e-gameplay.html
2. 2GAME.VN — “Webgame Naruto 568E hé lộ phiên bản Big Update siêu to siêu khổng lồ”: https://2game.vn/webgame-naruto-568e-he-lo-phien-ban-big-update-sieu-to-sieu-khong-lo-post290368.html
3. Game Naruto Online — “Nội dung siêu update tháng 1”: https://game-narutoonline.blogspot.com/2016/01/noi-dung-sieu-update-thang-1.html

Cả ba đều gần với bài giới thiệu/thông cáo được biên tập lại hơn là hướng dẫn thử nghiệm độc lập. KisuGame và 2GAME.VN cùng viết về bản cập nhật 22/12/2020, có dấu hiệu dùng chung chất liệu thông cáo; không nên tính là hai bằng chứng độc lập hoàn toàn.

## Nhóm 1 — Chiến đấu PvE vs PvP

| ID | Claim cộng đồng | Trích dẫn ngắn | Nguồn | Độ mạnh |
|---|---|---|---|---|
| CM-001 | Game được mô tả là chiến thuật đánh theo lượt. | “gameplay đánh theo lượt” | KisuGame | `guide_assertion` |
| CM-002 | Nhẫn Giả Tranh Bá liên máy chủ từng được mô tả có 10 lượt miễn phí/ngày, khiêu chiến thứ Ba–thứ Bảy. | “mỗi ngày sẽ có 10 lượt khiêu chiến miễn phí”; “từ thứ 3 đến thứ 7 hàng tuần” | KisuGame | `guide_assertion` |
| CM-003 | Thần Mộc tăng thuộc tính PvE. | “Thần Mộc thần thụ là tính năng tăng thuộc tính PVE cho người chơi” | KisuGame | `guide_assertion` |

### Chưa có nguồn cộng đồng đủ điều kiện

- Thứ tự hành động chính xác theo Tốc độ.
- Ảnh hưởng của hàng trước/giữa/sau tới thứ tự hành động.
- Cách tích, tiêu, hồi, giới hạn nộ; điều kiện dùng kỹ năng; khác biệt nộ PvE/PvP.
- Thứ tự ưu tiên giữa Miễn dịch, Bỏ qua khống chế, Siêu Né, Né Tức Thì, Thiên Thủ, Tử Vong Chủng và Hồi sinh.
- “Bỏ qua” một trạng thái nghĩa là xóa trạng thái, xuyên hiệu ứng phòng thủ hay chỉ bỏ qua xác suất kích hoạt.
- Tử Vong Chủng kích hoạt trước/sau hồi sinh, né tức thì, Thiên Thủ và hiệu ứng xóa trạng thái.
- Hồi sinh giữ lại nộ, buff, debuff, khống chế và vị trí hành động trong hiệp thế nào.
- Khác biệt cơ chế chiến đấu thuần túy PvE/PvP ngoài hai mô tả ở CM-002 và CM-003.

Một chủ đề diễn đàn 568Play về video vượt ải xuất hiện trong tìm kiếm bổ sung, nhưng lượt mở trang bị giới hạn tần suất và không xác định được tác giả/ngày đăng/video timestamp từ snippet. Chủ đề đó không được chuyển thành claim trong lượt này và nằm ở remaining.

## Nhóm 2 — Truyền thừa & đổi tướng

### Claim duy nhất

| ID | Claim | Trích dẫn ngắn | Nguồn | Cảnh báo |
|---|---|---|---|---|
| CM-004 | Cấm Thuật có thể truyền thừa; người truyền mất toàn bộ Cấm Thuật, người nhận chỉ nhận một bộ phận thuộc tính. | “Cấm Thuật có thể truyền thừa, sau khi truyền thừa, toàn bộ Cấm Thuật của người truyền thừa biến mất, người được truyền thừa sẽ nhận bộ phận thuộc tính người truyền thừa” | Game Naruto Online | Blog đăng lại nội dung cập nhật năm 2016, không phải thử nghiệm độc lập; không có tỷ lệ hao hụt. |

### Bảng giữ / hao hụt / mất

| Mục | Giữ | Hao hụt | Mất | Trạng thái bằng chứng |
|---|---|---|---|---|
| EXP | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |
| Tiềm năng | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |
| Chuyển sinh | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |
| Cấm Thuật | Người nhận nhận “bộ phận thuộc tính” của người truyền | Có hao hụt nhưng không rõ tỷ lệ/công thức | Người truyền mất toàn bộ Cấm Thuật | Một nguồn cũ, chưa kiểm chứng client |
| Giám định | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |
| Ngọc | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |
| Trang bị | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |
| Trang sức | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |
| Pháp Khí | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |
| Bát Môn | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |
| Huyết Kế | Chưa có nguồn | Chưa có nguồn | Chưa có nguồn | Remaining |

Không suy ra người nhận Cấm Thuật giữ nguyên cấp/bậc, vì nguồn chỉ nói nhận một phần thuộc tính. Cũng chưa phân biệt được bằng nguồn cộng đồng giữa truyền thừa thật với thao tác tháo/chuyển trang bị, ngọc hoặc trang sức.

## Nhóm 3 — Đường cong chi phí và mốc nâng cấp

### Ngọc cấp 13–17

Claim liên quan duy nhất là CM-005: bản cập nhật 22/12/2020 ra mắt “Ngọc hợp kích” và “Ngọc cứu viện” theo 2GAME.VN. KisuGame gọi một loại là “Ngọc tập kích”. Giữ cả hai tên gọi.

| Cấp đích | Nguyên liệu/số lượng | Tỷ lệ | Bảo lưu khi ghép/nâng | Nguồn cộng đồng |
|---|---|---|---|---|
| 13 | Chưa tìm thấy | Chưa tìm thấy | Chưa tìm thấy | Không có |
| 14 | Chưa tìm thấy | Chưa tìm thấy | Chưa tìm thấy | Không có |
| 15 | Chưa tìm thấy | Chưa tìm thấy | Chưa tìm thấy | Không có |
| 16 | Chưa tìm thấy | Chưa tìm thấy | Chưa tìm thấy | Không có |
| 17 | Chưa tìm thấy | Chưa tìm thấy | Chưa tìm thấy | Không có |

Bảng trên áp dụng cho cả ngọc thường và ngọc đặc biệt trong phạm vi tìm kiếm này. Tìm theo Ngọc Né Tránh, Ngọc Đỡ Đòn, Lõi Ngọc Vương Giả, Ngọc Thất Lạc, Ibiki và tên cũ Naruto 568E đều không cho bảng chi phí cộng đồng trích dẫn được.

Đối chiếu 2025 vs 2026: chưa thiết lập được mâu thuẫn luật, vì không có cặp nguồn cộng đồng cùng mô tả một mốc nâng ngọc ở hai năm. Số lượng vật phẩm trong gói sự kiện/nạp không được dùng thay chi phí nâng ngọc.

### Các hệ nâng còn lại

| ID | Hệ | Mốc/thông tin có nguồn | Chi phí | Nguồn |
|---|---|---|---|---|
| CM-006 | Thần Mộc | Ra mắt trong bản cập nhật 22/12/2020; tăng thuộc tính PvE | Không nêu | 2GAME.VN |
| CM-007 | Thần Mộc/Cánh Ninja | KisuGame viết Thần Mộc “liên kết cánh Ninja” | Không nêu | KisuGame |
| CM-008 | Cánh Ninja | Thêm Susanoo Kakashi, Susanoo Sasuke, Cửu Vĩ ngày 22/12/2020 | Không nêu | 2GAME.VN |
| CM-009 | Cánh Ninja | Nguyên liệu thu thập từ phó bản | Không nêu tên/số lượng/phó bản | KisuGame |
| — | Thần Dụ | Chưa có claim cộng đồng dùng được | Chưa tìm thấy | Remaining |
| — | Tiên Nhân Bảo Cụ | Chưa có claim cộng đồng dùng được | Chưa tìm thấy | Remaining |
| — | Thất Lạc Thần Khí | Chưa có claim cộng đồng dùng được | Chưa tìm thấy | Remaining |
| — | Cấm Thuật | Chỉ có claim truyền thừa CM-004, không có bảng chi phí nâng | Chưa tìm thấy | Remaining |
| — | Bí Thuật | Chưa có claim cộng đồng dùng được | Chưa tìm thấy | Remaining |
| — | Cây Thế Giới | Chưa có claim cộng đồng dùng được | Chưa tìm thấy | Remaining |

Không nội suy chi phí cấp chưa thấy, không tự thêm phần trăm, không biến đánh giá “dễ dàng” thành kết luận chi phí thấp.

## Nhóm 4 — Chu kỳ sự kiện & bảo lưu vật phẩm

Không có claim cộng đồng đủ điều kiện trong JSON cho nhóm này.

Chưa tìm thấy nguồn cộng đồng trực tiếp trả lời:

- Kẹo và Huy Chương của Đập Trứng còn sau đợt hay bị xóa.
- Lượt Vòng Quay chưa dùng reset lúc 0h, cuối đợt hay được bảo lưu.
- Điểm Hoan Lạc Tầm Bảo còn, bị xóa hay chuyển sang đợt sau.
- Vật phẩm/điểm của Túi Thanh Xà, Tiền Trang Làng Lá, Cây Rung Tiền, Thập Vĩ Tặng Quà, Hộp Bách Biến, Đặc Giá Mỗi Ngày, Cổ Vực Tầm Bảo xử lý thế nào khi hết đợt.
- Chu kỳ lặp cố định theo tuần/tháng/mùa của từng sự kiện.
- Nhận tay so với tự gửi qua thư, ngoài các snippet chính thức dùng để đối chiếu.

Không suy ra “còn bảo lưu” chỉ vì một thông báo không nhắc việc xóa vật phẩm.

### Đối chiếu chính thức giới hạn — không phải claim cộng đồng

Các điểm sau chỉ xuất hiện trong snippet chính thức khi tìm nguồn cộng đồng. Chúng được ghi để client-auditor kiểm chứng, không đưa vào JSON và không thay thế phần quét bài chính thức của worker khác:

- Vòng Quay có khác biệt tên/giới hạn giữa các đợt cuối 12/2026: một snippet ghi “Vòng Quay Đặc Biệt” với trần lượt rất cao, snippet khác ghi “Vòng quay Vàng” với trần 20 lượt/ngày. Giữ cả hai vế; chưa rõ biến thể khác nhau, đổi luật theo đợt hay lỗi sao chép.
- Mèo Trả Lễ có snippet mâu thuẫn ngày kết thúc tháng 11/2026. Giữ cả hai vế cho tới khi UI xác nhận.
- Giá búa Đập Trứng trong snippet cũ và snippet 2025–2026 khác nhau. Đây là khác biệt theo thời kỳ, không gộp thành một quy tắc hiện hành.
- Một số vật phẩm/điểm được snippet chính thức nói rõ sẽ bị xóa khi hết đợt, trong khi Kẹo/Huy Chương, điểm Hoan Lạc Tầm Bảo và lượt quay chưa thấy quy định tương đương. Không suy ra nhóm sau được bảo lưu.

## Mâu thuẫn quan trọng nhất

1. **Ngọc hợp kích vs Ngọc tập kích:** 2GAME.VN và KisuGame khác tên gọi cho loại ngọc ra mắt cùng đợt. Cần client xác nhận chính tả hiện tại.
2. **Thần Mộc liên kết Cánh Ninja hay hai hệ riêng:** KisuGame viết “liên kết”, 2GAME.VN liệt kê hai mục riêng. Chưa kết luận quan hệ cơ chế.
3. **Tính độc lập của nguồn:** KisuGame/2GAME.VN có thể cùng dựa vào thông cáo cập nhật; blog Cấm Thuật đăng lại thông báo. Ba nguồn không đồng nghĩa ba kiểm chứng độc lập.
4. **Sự kiện thay đổi theo đợt:** tên/giới hạn Vòng Quay, ngày Mèo Trả Lễ và giá búa Đập Trứng trong snippet chính thức không nhất quán theo thời gian. Không dùng một đợt suy ra chu kỳ cố định.
5. **Không có mâu thuẫn số chi phí** vì nguồn cộng đồng đã mở không công bố số lượng nguyên liệu cho các mốc được giao.

## Câu hỏi kiểm chứng ưu tiên cho client-auditor

### Ưu tiên cao

1. **M07/F108:** Tại Ibiki → Ngọc, ghi riêng từng loại ngọc thường/đặc biệt và từng cấp 13, 14, 15, 16, 17: tên chính xác, thuộc tính, nguyên liệu, số lượng, tiền phí, tỷ lệ và điều kiện mở. Phân biệt ghép/hợp thành với nâng cấp.
2. **M07/F107:** Thợ Rèn/Thợ Than có quy tắc giữ, hao hụt, trả lại hoặc mất nguyên liệu khi ghép/nâng thất bại không? Có vật phẩm khóa cấp/bảo hiểm không?
3. **M08/F038+F047:** Trợ giúp Trận Hình/Nhẫn Đội ghi thứ tự hành động theo Tốc độ và hàng thế nào; phá hòa khi Tốc độ bằng nhau ra sao?
4. **M01/F047 + M08/F047:** Tooltip kỹ năng/thiên phú có ghi rõ ưu tiên Miễn dịch, Bỏ qua khống chế, Siêu Né, Né Tức Thì, Thiên Thủ, Tử Vong Chủng, Hồi sinh không? Chỉ đọc mô tả, không thử trận.
5. **M22/F023:** Màn xem trước truyền thừa Cấm Thuật có tỷ lệ thuộc tính chuyển sang, phí, điều kiện và trạng thái sau truyền thừa của hai phía không? Chỉ xem trước, không xác nhận.
6. **M02/F088:** Đập Trứng/Shop Kẹo ghi Kẹo, Huy Chương, búa miễn phí còn hay mất sau ngày/đợt thế nào?
7. **M02/F084:** Vòng Quay hiện ghi tên, loại tiền, trần lượt/ngày và hạn dùng lượt chưa dùng thế nào?
8. **M03/F069:** Điểm Hoan Lạc Tầm Bảo và bản đồ đang mở dở xử lý thế nào khi hết đợt?

### Ưu tiên tiếp theo

9. **M20/F015+F021+F023+F026:** Bí Thuật, Huyết Kế, Cấm Thuật, Bát Môn gắn với tướng, nhân vật chính hay tài khoản; đổi tướng giữ/mất gì?
10. **M22/F022+F024+F025+F029:** Thần Dụ, Vật Chủ Giác Tỉnh, Tiên Nhân Bảo Cụ, Thất Lạc Thần Khí có tab, mốc, nguyên liệu, giới hạn và bảo lưu thế nào?
11. **M23/F027+F030+F034+F037:** Cây Thế Giới, Cánh Ninja, Thần Mộc, Ảo Nghĩa có cấu trúc nhánh/cấp và chi phí từng mốc ra sao; Thần Mộc có liên kết cơ chế với Cánh Ninja không?
12. **M09/F039+F042:** Giám định, Ngọc, Trang bị, Trang sức khi tháo/chuyển có giữ nguyên thuộc tính, bị khóa theo tướng, mất cấp hay tốn phí không?
13. **M25/F040+F046+F062:** Pháp Khí, Tiềm Năng/Chuyển Sinh và Gia Tộc/Huyết Kế giữ/mất thế nào khi đổi tướng hoặc truyền thừa?
14. **M04/F067+F073+F085:** Túi Thanh Xà, Tiền Trang Làng Lá, Cây Rung Tiền ghi hạn nhận, bảo lưu và xử lý phần bỏ lỡ thế nào?
15. **M30/F070+F071+F072+F076:** Thập Vĩ Tặng Quà, Hộp Bách Biến, Đặc Giá Mỗi Ngày, Cổ Vực Tầm Bảo reset/bảo lưu vật phẩm tạm ra sao?
16. **M31/F081+F082+F083:** Quà VIP, Giảm Giá Tranh Mua, Tặng Hồng Lợi có nhớ trạng thái đã nhận qua đợt hoặc ân hạn nhận thưởng không?
17. **M32/F086+F087+F063:** Đại Chiến Ngũ Ảnh, Mèo Trả Lễ, Hạng Nạp Liên máy chủ ghi xóa điểm, reset tích lũy và thời điểm phát thưởng thế nào?

## Remaining và nguồn chưa tiếp cận được

- Chưa tiếp cận được video cộng đồng đúng game có timestamp/transcript cho chiến đấu, truyền thừa, ghép/nâng Ngọc 13–17 hoặc bảo lưu sự kiện.
- Chưa mở được chủ đề diễn đàn 568Play về video vượt ải do giới hạn tần suất khi mở trang; chưa xác định tác giả, ngày đăng và timestamp video nên không lập claim.
- Nhóm Facebook người chơi và video không được lập chỉ mục tốt vẫn là khoảng trống; kết quả xã hội tìm được chủ yếu là fanpage chính thức, không tính là cộng đồng độc lập.
- Chưa có nguồn cộng đồng độc lập cho 10/11 mục truyền thừa/đổi tướng.
- Chưa có tỷ lệ hao hụt Cấm Thuật và chưa biết cơ chế năm 2016 còn áp dụng hay không.
- Toàn bộ đường cong chi phí Ngọc 13–17, tỷ lệ thành công và bảo lưu khi ghép/nâng vẫn trống.
- Chưa có chi phí số lượng cho Thần Dụ, Tiên Nhân Bảo Cụ, Thất Lạc Thần Khí, Cấm Thuật, Bí Thuật, Thần Mộc, Cây Thế Giới và Cánh Ninja.
- Chưa có bằng chứng cộng đồng quan sát ít nhất hai đợt để khẳng định chu kỳ sự kiện hoặc bảo lưu vật phẩm.
- Nguồn tương tự từ game Naruto khác bị loại, kể cả khi có hệ ngọc/Ibiki giống tên, vì chưa chứng minh cùng phiên bản cơ chế với 568Play.

## Kiểm tra riêng tư

Báo cáo không chứa định danh người chơi cá nhân, tên nhân vật cá nhân, định danh máy chủ, bang hội, cấp VIP cá nhân, số dư, đội hình cá nhân, lịch sử giao dịch hay ảnh client. Tên tác giả/kênh trong JSON chỉ là tên ấn phẩm/blog công khai.
