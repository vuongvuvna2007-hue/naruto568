# Kho tri thức phục vụ chơi Naruto 568Play

Repo là nơi quản lý nguồn, kiến thức game đã kiểm chứng và đồ thị. Mục tiêu sử dụng là giải thích và so sánh lựa chọn chơi theo mục tiêu PvE/PvP, thời gian, tài nguyên và rủi ro. Hồ sơ tài khoản có thời điểm dùng qua kênh riêng khi cá nhân hóa lời khuyên.

Hiện repo mới có bộ điều phối. Cấu trúc dưới đây là kế hoạch, chưa phải các tập dữ liệu đã điền hoặc đồ thị đã triển khai trên GitHub. Mở chiến dịch sau khi M01 được duyệt. Việc chuyển kiến thức sẵn có từ máy Codex cần kiểm nguồn và lọc thông tin riêng trước khi phát hành, không chờ Muse đọc lại hết.

| Đường dẫn dự kiến | Nội dung | Người ghi |
|---|---|---|
| reports/ | Quan sát UI nguyên gốc đã lọc, bất biến theo run | Muse qua PR |
| reviews/ | Dòng được chấp nhận, câu hỏi, lịch sử duyệt | Codex |
| knowledge/catalog/ | Tính năng, tên khác, đường vào, tab và điều kiện | Codex |
| knowledge/coverage/ | Phạm vi từng tính năng, tiến độ, khoảng trống, vị trí đọc tiếp | Codex |
| knowledge/sources/ | Trích đoạn cần thiết, đường dẫn gốc, hash, phiên bản, ngày và mức kiểm | Codex |
| knowledge/claims/ | Khẳng định độc lập, đơn vị, đối tượng áp dụng, thời hạn, dẫn nguồn | Codex |
| knowledge/systems/ | Hướng dẫn tổng hợp theo hệ thống dẫn tới claims | Codex |
| knowledge/conflicts/ | Hai nguồn xung đột, tác động và câu hỏi kiểm tiếp | Codex |
| knowledge/formulas/ | Công thức và bộ tính có điều kiện, kiểm thử độc lập | Codex |
| knowledge/graph-corpus/ | Corpus sinh từ tri thức đã duyệt có dẫn dòng | Codex |
| graph/ | Bản graph phát hành, thông tin build và hướng dẫn tra cứu | Codex |

## Kiểm tra độ phủ

Theo từng mã F, theo dõi riêng bản đồ tab/trang, điều kiện mở, đầu vào/nguồn, đầu ra/hiệu ứng, chi phí/mốc, giới hạn/reset, hạn/bảo lưu và cơ chế chiến đấu nếu liên quan. Mỗi mặt nhận một trong các trạng thái chưa khảo sát, đọc dở, có bằng chứng đã duyệt, bị chặn, không áp dụng có lý do. Lưu ngày kiểm, nguồn, giới hạn phạm vi và việc tiếp theo. Đọc màn đầu chỉ cập nhật bản đồ màn đầu.

Tách số đã xem, đã nộp, đã duyệt, còn mâu thuẫn và đang bị chặn. Báo riêng mẫu số chưa xác định, tab mới và cấp chưa mở. Không gộp tất cả thành một phần trăm hiểu game. Cập nhật lịch nghiên cứu lại cho đợt mới, thay luật và nội dung chỉ xuất hiện theo giờ.

## Khẳng định và đồ thị

Giữ ID tính năng F hiện có. Tướng, kỹ năng, vật phẩm, thuộc tính, tiền tệ, shop, hoạt động, đợt và điều kiện có ID riêng, cùng bảng tên khác và biến thể để tránh gộp nhầm. Khẳng định liên kết chủ thể → quan hệ → đối tượng/giá trị, giữ đơn vị, lượng, điều kiện, phiên bản/đợt, ngày hiệu lực và mức kiểm chứng.

Quan hệ dùng tên và chiều rõ như yêu cầu, sử dụng nguyên liệu, cung cấp phần thưởng, tăng thuộc tính, mở khóa, áp dụng cho, thay thế. Hai khẳng định khác điều kiện hoặc khác nguồn được giữ riêng. Không thêm cạnh vì cùng nằm trong menu hoặc có tên giống nhau. Mỗi khẳng định dẫn PR, SHA tệp báo cáo, run, chỉ số dòng quan sát và dẫn dòng corpus. Suy luận, câu UI và cơ chế kiểm thực tế có mức xác minh khác nhau. EXTRACTED chỉ xác nhận câu trong nguồn.

Ở dự án hiện hữu, Graphify chỉ nhận knowledge/graph-corpus. Khi đưa tri thức vào, kiểm chuẩn hóa, trích lại phần ngữ nghĩa thay đổi và chạy bộ xây/kiểm graph theo skill đã ghim. Không quét toàn repo để gom prompt, code, báo cáo mẫu và dữ liệu chưa duyệt vào quan hệ game. Không dùng đồ thị thay hồ sơ tài khoản mới hoặc máy tính chi phí.

## Câu hỏi nghiệm thu giá trị sử dụng

- Nguyên liệu này đến từ đâu, dùng ở đâu, có hết hạn không, nguồn nào xác nhận?
- Tới mốc nâng tiếp theo cần những gì, bao nhiêu, giới hạn ở đâu, số chưa biết nào ngăn tính đủ chi phí?
- Thay tướng hoặc truyền thừa sẽ giữ/mất gì theo đúng phiên bản?
- Cơ chế nào ảnh hưởng PvE/PvP, kích hoạt vào lúc nào, có điều kiện nào chưa kiểm?
- Đợt hiện tại xóa tài nguyên nào, nhận trước hạn nào, phí tính theo Vàng hay Lễ Kim?
- Với snapshot riêng có giờ và mục tiêu được giao, nên ưu tiên gì, chi thêm đến đâu, có phương án giữ tài nguyên nào và độ bất định ra sao?

Mỗi câu trả lời cần đường đi và nguồn đủ để người dùng kiểm lại. Nếu thiếu cơ chế hay số liệu đầu vào, trả đúng phần thiếu và giao nhiệm vụ tiếp. Một repo toàn diện vẫn phải ghi rõ phần chưa biết và lịch sử thay đổi.
