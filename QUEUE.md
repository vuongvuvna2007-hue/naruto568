# Hàng đợi Muse

Mỗi dòng là một prompt, dùng chung [START.md](START.md) và [giới hạn thao tác](AGENTS.md). Tra đúng mã trong [routes.tsv](routes.tsv). Cột trạng thái trong routes là lịch sử. Không mặc định lịch hay tên cũ còn đúng.

Chọn theo thứ tự dưới đây, bỏ qua mã có PR đang mở. Với mỗi M, xem tên run mới nhất theo thứ tự chữ trong reports/ trên main. Chưa có thì làm mới. Có báo cáo mà chưa có reviews/ cùng tên thì chờ duyệt và chuyển dòng khác. Nếu có review, chỉ trạng thái `again` được làm tiếp theo ghi chú. Bỏ qua `hold` và `accepted`. Nếu không liệt kê được PR hoặc tệp, dừng để tránh trùng. Không tự lặp nhiệm vụ trong một phiên.

| Mã | Phạm vi | Câu hỏi cần trả lời |
|---|---|---|
| M01 | F047 | Thanh dưới → Nhẫn Đội. Rê lên tên/biểu tượng kỹ năng và thiên phú Main, Lục Đạo Naruto nếu có thể xem an toàn. Cần tên đầy đủ, mục tiêu, hệ số, số lượt, miễn/giải hiệu ứng nếu hiển thị. Thuộc tính cơ bản đã xem, bỏ qua. Không công bố tướng nào thuộc tài khoản. |
| M02 | F088 F084 | Đập Trứng có ghi Kẹo còn sau đợt không? Vòng Quay ghi loại tiền và điều kiện lượt ở đâu? Ghi riêng từng tab và hạn, chỉ khi còn đợt. Không làm mới, không quay. |
| M03 | F075 F089 F069 | Đối chiếu hạn, đơn vị, cách tính điểm và trần của từng bảng. Không gộp hai bảng trả lễ. Chỉ chép chính sách hiển thị, bỏ bộ đếm cá nhân. |
| M04 | F067 F073 F085 | Xác định tab còn hiệu lực, điều kiện liên tục, ngày nhận, xử lý bỏ lỡ. Nếu chỉ còn biểu tượng, số mẫu hay bảng trắng, ghi bị chặn. |
| M05 | F054 F036 | Đọc mô tả nhiệm vụ, mốc điểm, dải cấp áp dụng, cách phân biệt thưởng cơ bản với x2 và giờ đặt lại. Không chạm vào dòng có thể nhận. |
| M06 | F065 | Tìm trợ giúp hoặc xem trước công thức Gai Cực Hạn và đầu ra Kukuo-Han. Rê từng ô để ghi tên vật liệu theo thứ tự, lượng, điều kiện. Không chọn vật liệu hay bấm phân giải. |
| M07 | F108 F107 | Đọc loại ngọc thường Né Tránh/Đỡ Đòn cấp 13–17 nếu có bảng. Ghi từng cấp với %, phân biệt ngọc đặc biệt. Thợ rèn có quy tắc giữ/mất gì? Không ghép hay rèn. |
| M08 | F038 F047 | Trợ giúp về hàng trước/giữa/sau, thứ tự ra đòn, điều kiện chuyển sinh và tiềm năng, giới hạn truyền thừa. Tách mô tả kỹ năng Kabuto Snake nếu xem được. Không đọc chỉ số cá nhân. |
| M09 | F039 F042 | Lập bản đồ nhóm túi và tab trang bị. Từ tooltip ghi nguồn, công dụng, hạn, khóa, phí mốc kế và phần được kế thừa. Không dùng, tháo, sắp xếp hoặc đếm đồ cá nhân. |
| M10 | F031 F033 F016 | Giờ mở theo ngày, đăng ký, điều kiện tham gia, thưởng và cách xử lý ngoài giờ. Không đăng ký. Bỏ bảng xếp hạng người chơi. |
| M11 | F094 F100 F095 F097 | Đối chiếu tên cổng Cổ Thần và hướng dẫn NPC. Iruka có bảng thông tin nào? Kakashi ghi hạn biến hình thế nào? Chỉ xem đối thoại chắc chắn không nhận nhiệm vụ. |
| M12 | F099 F102 F104 F106 | Chỉ quan sát nhãn ngoài và tooltip. Phân biệt hạn tân thủ, liên kết nhiệm vụ, lối tắt và tốc độ. Không kích hoạt. |
| M13 | F105 F048 | Tìm hướng dẫn chiến báo công khai từ nhãn hoặc trợ giúp đấu trường. Ghi cách phân biệt PvE/PvP và đọc thứ tự lượt nếu được mô tả. Không mở liên kết, phát trận, đọc tên đối thủ hay xóa cache. |
| M14 | F055 F056 F057 | Đối chiếu khung giờ, điều kiện và trần thưởng của ba hoạt động bắt thú. Không tham gia. |
| M15 | F058 F059 F060 | Ghi cửa sổ đăng ký, diễn ra, nhận thưởng, reset và lịch chồng giờ; phân biệt ngày trong tuần. |
| M16 | F001 F007 F009 F017 | Xác định nguồn điểm, yêu cầu cấp, mốc miễn phí và ngày đặt lại. Chỉ xem mô tả, không dùng trợ thủ. |
| M17 | F004 F005 F006 F008 | Bảng ải ghi vé, điều kiện mở, số lượt gốc, quét và reset thế nào? Đối chiếu chính tả lối F008. Không vào trận. |
| M18 | F011 F012 F013 F014 | Ghi cơ chế tầng, tài nguyên rơi, nguồn lượt và tiêu chí thắng từ trợ giúp, không tự mở ải. |
| M19 | F018 F028 F035 | Lập bản đồ tab, điều kiện vào bản đồ, độ khó, giới hạn, mốc thưởng, quy tắc vượt nhanh. Không di chuyển hoặc khiêu chiến. |
| M20 | F015 F021 F023 F026 | Đọc yêu cầu mở, thuộc tính tăng, giới hạn cấp và cơ chế giữ/mất khi đổi tướng. Phân biệt các loại EXP. |
| M21 | F019 F020 F052 | Điều kiện kích liên kết, chiêu mộ, tướng dự bị và cách ghi xác suất hoặc bảo đảm. Không mời, chiêu hay mở gói. |
| M22 | F022 F024 F025 F029 | Phân loại vật liệu, chỉ số, mốc nâng, điều kiện chuyển và nơi nhận từ tooltip. Không nâng thử. |
| M23 | F027 F030 F034 F037 | Bản đồ tầng và nhánh, giới hạn cấp, kỹ năng bị động và chi phí niêm yết tới mốc kế. |
| M24 | F032 F041 F044 | Phân biệt thú triệu hồi, liên kết, thông linh, chủ động/bị động, phạm vi hiệu lực và tài nguyên. |
| M25 | F040 F046 F062 | Đọc điều kiện đột phá, hao hụt, chỉ số cộng và cơ chế thừa kế. Chỉ dùng trợ giúp chung. |
| M26 | F002 F003 F010 F045 | Chỉ đọc trợ giúp chung về vai trò, lịch, giới hạn và thưởng. Bỏ qua danh sách thành viên, bắt giữ, tương tác và đóng góp. |
| M27 | F049 F050 F051 F066 | Ghi điều kiện miễn phí, phí thêm, reset và xử lý bỏ lỡ. Nếu mở bảng có thể tự điểm danh, chỉ quan sát từ ngoài. |
| M28 | F053 F064 F090 | So sánh đơn vị giá, lượng mỗi gói, giới hạn, kỳ đổi hàng và loại tiền. Không vào bước mua. |
| M29 | F068 F074 F077 F079 | Đọc quy tắc quyền lợi công khai, thời hạn và cách tính ngày, phân biệt vĩnh viễn với gia hạn. Không ghi VIP cá nhân. |
| M30 | F070 F071 F072 F076 | Xác định kỳ, điều kiện tham dự, vật phẩm tạm, mốc ngày, kết thúc và xử lý phần dư. |
| M31 | F081 F082 F083 | Ghi giới hạn mua, cách xác định mốc, loại hoàn trả, ngày reset và hình thức nhận từ trợ giúp. |
| M32 | F086 F087 F063 | Xem luật tính điểm, giới hạn và kết thúc. Chỉ xem nhãn ngoài nếu có bảng xếp hạng cá nhân. |
| M33 | F091 F092 F093 F096 | Xác định tên bảng đích và tab phụ từ các đối thoại NPC an toàn. Không xác nhận dịch chuyển hay nhiệm vụ. |
| M34 | F098 F109 F110 F078 | Ghi điều kiện mở, tác dụng công khai, giới hạn và nhãn nhận thưởng. Không đổi nhân vật, nhận bổng hay công bố hồ sơ. |
| M35 | F043 F061 F080 F101 F103 | Chỉ lập bản đồ nhãn ngoài ngay trên giao diện chính. Tuyệt đối không vào các mục thư, code, bảo vệ, thanh toán hay chat. Không nhìn nội dung tin. Nếu không tách được thì bỏ qua và ghi blocked. |

Khi phát hiện lối mới, ghi tên, đường vào và phần chưa kiểm ở remaining dưới mã cha. Codex sẽ đối chiếu trùng tên và giao lượt sau. Không tự mở rộng phạm vi.
