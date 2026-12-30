# Naruto 568Play · Sổ khảo sát client

Muse đọc giao diện game và nộp bằng chứng. Codex giao việc, đối chiếu, đặt câu hỏi tiếp theo và cập nhật kho tri thức riêng. Repo này công khai. Chỉ đăng cơ chế game đã loại thông tin cá nhân.

| Tôi muốn | Mở |
|---|---|
| Bắt đầu hoặc tiếp tục một phiên Muse | [Prompt điều phối](START.md) và [quy tắc an toàn](AGENTS.md) |
| Xem mục tiêu và đường vào | [Hàng đợi](QUEUE.md) và [110 lối vào ban đầu](routes.tsv) |
| Nộp kết quả | [Ví dụ giả lập](templates/report.json) và [các PR đang mở](../../pulls) |
| Duyệt hoặc giao lại | [Hướng dẫn Codex](REVIEW.md) và [mẫu duyệt](templates/review.json) |

## Theo dõi

Chạy `python tools/muse.py status` trên nhánh main để xem việc tiếp theo. Kiểm tra thêm các PR mở trên GitHub. Lệnh chạy ngoại tuyến bằng Python 3.10+ và chỉ đọc JSON. Dữ liệu mới bắt đầu từ báo cáo đầu tiên, các mẫu không được tính.

Mốc 28/12/2026 có 95 mục đã mở màn đầu, 6 mục đọc dở và 9 mục mới thấy lối vào. Đợt 30/12 đã đọc một số trợ giúp sự kiện và thuộc tính tướng. Hàng đợi tập trung vào câu còn thiếu. Số lối vào đã xem không đo mức hiểu cơ chế. Tab con và lối mới cần tiếp tục được ghi nhận.

GitHub lưu nhiệm vụ, PR và quyết định duyệt. Kết nối GitHub không tự khởi chạy Muse hoặc Codex. Mỗi phiên được gọi riêng. Không có quyền tự động chơi, tự gộp PR hay tự đồng bộ hồ sơ cá nhân.
