# Hướng dẫn `account-snapshots/` (Ủy quyền riêng từ chủ repo)

> **CẬP NHẬT ỦY QUYỀN (30/12/2026 22:32 +07:00):** Chủ tài khoản / chủ repo (`vuongvuvna2007-hue`) đã cho phép đẩy **dữ liệu chỉ số gameplay** của tài khoản lên thư mục `account-snapshots/` trong repo này để phục vụ phân tích tối ưu PvP. Ủy quyền này **KHÔNG** thay đổi quy tắc của luồng `reports/` (`muse/*`) và `research-inbox/` (`research/*`).

## Quy cách nhánh & PR
- Nhánh riêng: `snapshot/<tên-đợt>` (ví dụ `snapshot/account-pvp-20261230`), không đẩy vào `muse/*` hay `reports/` để tránh kích hoạt kiểm tra `tools/muse.py pr`.
- Tiêu đề PR: `[Account Snapshot] PvP Account Audit YYYY-MM-DD` (không tự merge).
- Chỉ lưu tệp văn bản `.json` và `.md` (UTF-8 không BOM). Được phép **commit + push tăng dần sau từng chặng** để không mất dữ liệu nếu phiên bị gián đoạn qua đêm.

## Được phép nộp trong `account-snapshots/`
- Tổng quan nhân vật (VIP, cấp/chuyển sinh, chiến lực PVE/PVP), số dư tiền tệ và phôi trong game (`Vàng`, `Lễ Kim`, `Bạc`, `Ryo`, `Khiêu Chiến Lệnh`, `Huy Chương`, `Điểm Shop NG`, `Mảnh Tà Ác`, `Cổ Thần`, `Đá Ấn`, `Đá Thất Lạc`, `Áo Nghĩa`, `Tinh Khí`, `Trái Năng Lượng`...).
- Chỉ số `PVP` / `PVE`, kỹ năng, thiên phú của cả 5 tướng xuất chiến và danh sách tướng dự bị.
- Trang bị, trang sức, pháp khí, bảo cụ, sổ nhiệm vụ, ngọc đang khảm và kho ngọc dự bị.
- Mức đầu tư Cấm Thuật, Huyết Kế Giới Hạn, Vật Chủ Giác Tỉnh, Bát Môn, Bí Thuật.
- Thông Linh Thú (chủ/phụ/kho), Liên Kết Linh Thú, Ninja Liên Kết, Vĩ Thú / Hồn Trận, Cánh Ninja, Thần Mộc, Sách Áo Nghĩa, Cổ Thần Chi Lộ.
- Phôi PvP giá trị trong túi đồ, công thức `F065`, danh mục/giá 4 shop PvP.
- Tóm tắt 2–3 chiến báo có sẵn (ẩn tên người chơi khác thành `Đối thủ A/B/C`) và 3 kiểm tra UI còn treo.

## Vẫn TUYỆT ĐỐI CẤM (không bao giờ được nộp)
- Tên tài khoản đăng nhập (username / login ID), mật khẩu, email, số điện thoại, mã bảo vệ.
- Cookie, token, khóa API, URL phiên đăng nhập.
- Thông tin thanh toán / nạp thẻ / lịch sử giao dịch ngoài game.
- Nội dung chat, thư riêng, tin nhắn thành viên khác.
- Ảnh chụp màn hình (`.png`, `.jpg`, `.webp`...) và tệp nén (`.zip`).
