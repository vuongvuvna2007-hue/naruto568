# Naruto 568Play · Kho tri thức game

Mục tiêu là lưu tri thức Naruto 568Play có nguồn, công thức, lịch sử thay đổi và đồ thị để hỗ trợ lựa chọn đội hình, nâng cấp, hoạt động và sự kiện. Muse dùng tài khoản game do chủ dự án cung cấp để khảo sát giao diện. Codex kiểm chứng và biên tập kiến thức vào repo. Repo công khai, hồ sơ cá nhân được giữ ở kênh riêng.

Xem [phạm vi kho tri thức](KNOWLEDGE_PLAN.md), [siêu prompt sau M01](SUPERPROMPT.md) và [skill khảo sát client](skills/client-audit/SKILL.md). Hiện ở giai đoạn thử M01. Chỉ mở chiến dịch toàn diện sau khi Codex duyệt bằng chứng M01 và cập nhật chỉ dẫn trên main.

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
