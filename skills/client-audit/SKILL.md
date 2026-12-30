---
name: naruto-client-audit
description: Khảo sát có bằng chứng từng tab, trang và tooltip của Naruto 568Play bằng tài khoản người dùng, ghi phần thiếu và tự kiểm trước khi nộp.
license: CC0-1.0
---

# Quy trình khảo sát bắt buộc

Đây là skill do Codex biên soạn cho dự án theo yêu cầu chủ tài khoản. Đọc kèm AGENTS.md và START.md. Đọc hai skill tham khảo trong ../deep-research/SKILL.md và ../verification-before-completion/SKILL.md khi bắt đầu chiến dịch hoặc khi phiên bản thay đổi. Áp dụng bằng cách chia câu hỏi, tìm bằng chứng gốc, tự kiểm từng yêu cầu và công khai phần còn thiếu. Nếu Muse không có cơ chế cài skill thì đọc các tệp như chỉ dẫn trong phiên. Không báo đã cài khi chưa có kết quả cài đặt. Không cần cài đặt để khảo sát.

## Trước khi mở một bảng

1. Đọc nhiệm vụ và phần bàn giao gần nhất. Viết danh sách các câu cần trả lời trong phạm vi phiên. Dùng tài khoản của chủ dự án đã đăng nhập. Nếu mất phiên, cần mã hoặc không chắc đúng tài khoản, báo riêng cho chủ dự án và dừng. Không ghi định danh để chứng minh đăng nhập.
2. Kiểm tra màn hình mới. Chỉ mở khi đã xác định đó là điều hướng an toàn. Nếu bấm tab có khả năng tự nhận, tự tham gia hoặc thay đổi cài đặt thì bỏ và ghi lý do. Đóng hoặc che chat để tránh đọc nội dung riêng.
3. Với bảng an toàn, nhận diện tên chính, tab con, thanh cuộn, phân trang và trợ giúp. Ghi thứ tự khảo sát. Không coi các nút tác động là mục phải bấm để đủ độ phủ.

## Với từng tab an toàn

- Đợi tải xong rồi ghi đúng tiêu đề. Cuộn từng đoạn có phần chữ chồng lên nhau để không bỏ dòng. Đọc từ đầu đến cuối. Chỉ bấm trang tiếp theo khi chắc đó là phân trang. Không dùng nút Làm mới để đổi nội dung. Nếu chưa tới cuối thì phải ghi vị trí tiếp tục.
- Với mỗi mục trong phạm vi nhiệm vụ, đọc tooltip tên, cấp/bậc, số lượng mỗi gói, điều kiện, tác dụng, giới hạn, đơn vị giá, thời hạn và cơ chế giữ/mất. Mục không hiển thị phải ghi chưa rõ. Không suy tên vật liệu từ icon. Với tooltip có nhiều trang, ghi rõ trang đã đọc và phần chưa xem.
- Kỹ năng phải giữ đúng mục tiêu, số mục tiêu, thời điểm kích hoạt, điều kiện, hệ số, loại sát thương, xác suất, thời lượng và hiệu ứng đi kèm mà UI thực sự viết. Không rút thành nhận xét như mạnh/yếu. Phân biệt phần không được đề cập với giá trị bằng 0.
- Mỗi con số phải đi cùng đơn vị và phạm vi. Nếu câu cần nhiều dòng mới đủ nghĩa, chia nhiều quan sát và ghi đường dẫn chung. Giữ phủ định, ngoại lệ và dấu %. Không tự điền công thức hay xác suất.
- Trợ giúp ghi một luật, màn chính ghi luật khác thì giữ cả hai với vị trí và giờ. Không chọn tùy ý một bên. Dữ liệu cũ không thay bằng chứng hiện tại. Không dùng bộ đếm mẫu để kết luận.
- Chép văn bản cần thiết để kiểm chứng từng khẳng định. Không chép nội dung riêng, lời thoại truyện hoặc đoạn văn dài không phục vụ cơ chế. Không đưa toàn bộ ảnh client lên repo.

## Trước khi rời một tab

Trả lời đủ các câu sau bằng quan sát đã ghi hoặc mục remaining.

1. Tab nào, trang nào đã xem, có tới dòng cuối chưa?
2. Những mục hoặc tooltip nào trong phạm vi đã đọc, cái nào chưa đọc và vì sao?
3. Câu hỏi nhiệm vụ nào đã có câu chữ gốc, câu nào còn thiếu điều kiện hoặc đơn vị?
4. Có nguồn nguyên liệu, nơi sử dụng hoặc lối mới nào cần Codex liên kết/giao tiếp?
5. Có ngày hết đợt, điều kiện server hoặc cấp không thể xác định không?

## Trước khi nộp

Đọc lại từng finding so với quote trong cùng dòng. Kiểm từ khóa phủ định, số, dấu %, thời điểm và phạm vi. Nếu chưa khớp thì sửa hoặc chuyển blocked. Đối chiếu danh sách ban đầu theo từng câu, không coi JSON hợp lệ là đã nghiên cứu đủ.

Trong remaining, dành một dòng cho mỗi tab/trang/mục chưa đọc và thao tác an toàn kế tiếp. Kèm một dòng kiểm kê tổng số tab/trang/mục đã xem so với số nhận diện được, nếu đã biết mẫu số. Nếu không biết mẫu số, ghi chưa xác định tổng. Dòng kiểm kê không phải bằng chứng cơ chế. Không dùng số lượng dòng báo cáo làm số tính năng hiểu đầy đủ.

Lập báo cáo theo mẫu hiện hành, tối đa 12 quan sát một phiên. Đọc lại quyền riêng tư, chạy kiểm tra JSON nếu có môi trường, đọc kết quả thật. Trả link PR đã tạo. Nếu không có công cụ, nói rõ kiểm tra cấu trúc được làm thủ công. Không báo kiểm thử đạt khi chưa chạy. Hết phiên thì lưu tiến độ thật, không bịa phần thiếu để báo xong.

Không cần có nhiều agent. Đặc biệt không mở cùng tài khoản game ở nhiều agent hoặc máy để chạy song song. Các skill tham khảo không cho phép vượt giới hạn tài khoản hoặc điều hướng game.
