# Product backlog và tiêu chí nghiệm thu

Phiên bản 0.2 | 24/10/2026 | Mục tiêu offline đã xác nhận; phạm vi chi tiết và thứ tự dưới đây là đề xuất

Must = cần cho MVP cốt lõi đang đề xuất; Should = chỉ đưa vào khi được chọn và có năng lực. Chưa ước lượng story point hoặc lịch sprint.

## 1. Danh sách ưu tiên và truy vết

| Thứ tự | Story | Giá trị cho người dùng | Mức | Yêu cầu | Phụ thuộc |
|---|---|---|---|---|---|
| 0 | US-00 | Có dữ liệu chính văn từ PDF để ứng dụng đọc được | Must | FR-17 | PDF đã mở; D-03, D-12 |
| 1 | US-01 | Nội dung đúng, có nguồn và sẵn sàng đọc | Must | FR-01, FR-02, FR-04, FR-16 | US-00; D-01, D-03 |
| 2 | US-02 | Mở đúng sách–chương–câu | Must | FR-03, FR-07 | US-01; danh mục tên sách |
| 3 | US-03 | Tiếp tục đọc nơi đã dừng | Must | FR-05 | US-02 |
| 4 | US-04 | Đọc và thao tác cốt lõi không có mạng | Must | FR-06 | US-01, US-02, US-03, US-05, US-06, US-07 |
| 5 | US-05 | Tìm lại đoạn theo địa chỉ hoặc từ nhớ được | Must | FR-07, FR-08 | US-01, US-02; D-07 |
| 6 | US-06 | Lưu dấu trang và mở lại | Must | FR-09 | US-01, US-02 |
| 7 | US-07 | Đọc thoải mái với hiển thị phù hợp | Must | FR-10 | US-01 |
| 8 | US-08 | Hiểu và quản lý dữ liệu cá nhân | Must | FR-15 | US-06 |
| 9 | US-09 | Tô sáng và ghi chú suy ngẫm | Should | FR-11, FR-12 | US-06; phát hành ghi chú cùng US-10 |
| 10 | US-10 | Sao lưu và nhập lại dữ liệu cá nhân | Should | FR-13 | US-06; kết hợp US-09 nếu được chọn |
| 11 | US-11 | Chia sẻ đoạn Kinh Thánh có trích nguồn | Should | FR-14 | US-02; quyền trích dẫn ở D-03 |

Thứ tự thể hiện giá trị ưu tiên. US-04 là kiểm chứng luồng offline tổng thể nên hoàn tất sau các chức năng phụ thuộc; không phải thứ tự triển khai tuần tự.

## 2. User stories và acceptance criteria

### US-00 — Chuyển PDF một lần

Là chủ dự án, tôi muốn chuyển PDF đã cung cấp thành dữ liệu văn bản để dùng ổn định trong ứng dụng offline.

- **AC-00.1:** Xuất toàn bộ trang thành TXT UTF-8 và dữ liệu từng trang, có số trang nguồn, hash nguồn và manifest; không lưu mật khẩu.
- **AC-00.2:** Tách cấu trúc sách/chương/câu khi có bằng chứng rõ; giữ tiêu đề/chú thích riêng với chính văn; báo ngoại lệ thay vì đoán hoặc tự viết lại câu.
- **AC-00.3:** Kiểm tra trang thiếu/rỗng, lỗi ký tự, đánh số chương/câu, trùng/lặp và tính toàn vẹn; không giả định trước tổng số sách/câu của PDF.
- **AC-00.4:** Người duyệt nội dung đối chiếu nguồn và xử lý ngoại lệ trước khi đóng gói. File text trích được chưa đồng nghĩa bộ nội dung đã đủ chuẩn phát hành.
- **AC-00.5:** Người dùng ứng dụng chỉ đọc dữ liệu đã chuẩn bị; không phải tải PDF, cung cấp mật khẩu hoặc thực hiện chuyển đổi.

### US-01 — Nội dung tin cậy, vào đọc ngay

Là người đọc, tôi muốn mở bản Kinh Thánh rõ nguồn để biết mình đang đọc đúng bản dịch đã chọn.

- **AC-01.1:** Với bản cài sạch có gói lõi hợp lệ, khi mở lần đầu trong chế độ máy bay, người dùng vào được màn hình đọc mà không cần tài khoản hoặc cấp quyền thông báo.
- **AC-01.2:** Trang thông tin hiển thị tên bản dịch, mã, ngôn ngữ, nguồn, phiên bản gói và thông tin ghi nhận quyền theo bộ nội dung đã duyệt.
- **AC-01.3:** Danh mục, thứ tự sách, nhãn chương/câu, chính văn và chú thích nếu có khớp nguồn chuẩn; so sánh tự động toàn bộ gói theo NFR-03 và duyệt mẫu hiển thị.
- **AC-01.4:** Gói lỗi/thiếu/sai phiên bản không được đánh dấu sẵn sàng. Cập nhật gói thất bại giữ gói hợp lệ cũ và dữ liệu cá nhân; bản cài không có gói hợp lệ hiển thị hướng dẫn phục hồi.
- **AC-01.5:** Khi cập nhật làm mất tham chiếu đã lưu và không có ánh xạ được duyệt, ứng dụng giữ mục cá nhân, gắn trạng thái cần xử lý và không tự chuyển sang câu khác.

### US-02 — Điều hướng đúng đoạn

Là người đọc, tôi muốn chọn sách–chương–câu để đến đúng đoạn cần đọc.

- **AC-02.1:** Chọn một sách, chương và câu có trong gói mở đúng bản dịch và câu; câu đích nhìn thấy và được nhận biết rõ trên màn hình.
- **AC-02.2:** Đến cuối sách, chuyển chương sau mở chương đầu sách kế tiếp theo danh mục; tại đầu/cuối toàn bộ nội dung, không điều hướng ra ngoài phạm vi.
- **AC-02.3:** Tham chiếu không tồn tại báo rõ phần không hợp lệ, giữ dữ liệu nhập để sửa; không thay bằng chương/câu gần nhất.
- **AC-02.4:** Tên viết tắt/không dấu chỉ được giải theo danh mục đã duyệt. Biệt danh mơ hồ hiển thị lựa chọn; không tự đoán một sách.

### US-03 — Tiếp tục đọc

Là người đọc, tôi muốn quay lại đoạn đang đọc để tiếp tục mà không phải tìm lại.

- **AC-03.1:** Sau khi rời màn hình đọc hoặc đưa ứng dụng về nền rồi đóng và mở lại, bản dịch, chương và câu neo đã lưu được khôi phục.
- **AC-03.2:** Khi thay cỡ chữ hoặc xoay màn hình, câu neo vẫn nhìn thấy; không yêu cầu giữ nguyên tọa độ pixel.
- **AC-03.3:** Khi chưa có lịch sử, mở chương đầu của sách đầu trong danh mục bản dịch đã duyệt; người dùng luôn có thể chọn đoạn khác.

### US-04 — Sử dụng offline

Là người không có mạng ổn định, tôi muốn đọc và tìm đoạn đã có trên máy bất cứ lúc nào.

- **AC-04.1:** Với gói lõi hợp lệ, bật chế độ máy bay và khởi động lại thiết bị; chọn sách/chương, mở tham chiếu, tìm từ khóa, xem/thêm/xóa dấu trang và chỉnh hiển thị đều thành công.
- **AC-04.2:** Tác vụ đọc không chờ timeout mạng hoặc yêu cầu xác thực online trước khi hiển thị nội dung cục bộ hợp lệ.
- **AC-04.3:** Nếu một chức năng mở rộng cần mạng, thông báo đúng lý do và cho tiếp tục đọc offline; không chặn toàn bộ màn hình đọc.
- **AC-04.4:** Nếu US-09 được đưa vào bản phát hành, tạo/sửa/xóa ghi chú và tô sáng cũng được kiểm tra sau khi đóng/mở lại trong chế độ máy bay.

### US-05 — Tìm kiếm tiếng Việt

Là người chỉ nhớ một địa chỉ hoặc vài từ, tôi muốn tìm đoạn tương ứng mà không cần gõ đúng dấu tiếng Việt.

- **AC-05.1:** Bộ kiểm thử có truy vấn hoa/thường, có/không dấu, Unicode tổ hợp/dựng sẵn và đ/d. Các cặp tương đương trả cùng tập tham chiếu trong chế độ tìm không dấu.
- **AC-05.2:** Với chế độ giữ dấu, chỉ bỏ qua hoa/thường và chuẩn hóa Unicode; các trường hợp có/không dấu không bị gộp ngoài quy tắc đã duyệt.
- **AC-05.3:** Truy vấn nhiều từ trả các câu chứa đủ từ hoàn chỉnh, không bắt buộc đúng thứ tự; không trả kết quả chỉ khớp một phần của từ hoặc cần ghép qua hai câu.
- **AC-05.4:** Kết quả theo thứ tự sách–chương–câu, có mã bản dịch và đoạn trích nguyên văn. Chọn kết quả đến đúng câu; quay lại giữ truy vấn và vị trí danh sách.
- **AC-05.5:** Truy vấn trống hoặc không có kết quả hiển thị trạng thái phù hợp, cho sửa truy vấn; không tạo lỗi ứng dụng hoặc kết quả giả.
- **AC-05.6:** Với tập truy vấn và thiết bị chuẩn, đạt NFR-02. Bộ truy vấn mong đợi phải được người duyệt nội dung xác nhận trước khi triển khai.

### US-06 — Dấu trang

Là người đọc, tôi muốn lưu một câu để mở lại dễ dàng.

- **AC-06.1:** Thêm dấu trang offline rồi đóng/mở ứng dụng vẫn thấy mục đó trong Đã lưu; mở lại đúng bản dịch và câu.
- **AC-06.2:** Thêm cùng tham chiếu hai lần không tạo bản ghi trùng. Xóa dấu trang không sửa chính văn hoặc xóa mục cá nhân khác.
- **AC-06.3:** Chỉ báo thành công khi lưu được; nếu hết dung lượng, báo lỗi có thể hiểu và không hiển thị trạng thái đã lưu sai.

### US-07 — Hiển thị dễ đọc

Là người đọc, tôi muốn chỉnh chữ và giao diện để đọc thoải mái trên thiết bị của mình.

- **AC-07.1:** Thay cỡ chữ hoặc sáng/tối/theo hệ thống có hiệu lực ngay và được lưu qua lần mở sau.
- **AC-07.2:** Ở mức chữ hệ thống 200%, đọc và các tác vụ điều hướng/tìm/lưu vẫn dùng được; không cắt chính văn hoặc che nút chính.
- **AC-07.3:** Trình đọc màn hình đọc được chính văn và nhãn điều khiển theo thứ tự hợp lý; nút chỉ có biểu tượng vẫn có nhãn; trạng thái lỗi và dấu trang không chỉ biểu đạt bằng màu.

### US-08 — Quản lý dữ liệu cá nhân

Là người đọc, tôi muốn biết dữ liệu được lưu ở đâu và xóa khi cần.

- **AC-08.1:** Trang thông tin giải thích dữ liệu nào lưu cục bộ, giới hạn khôi phục khi gỡ/đổi máy và chính sách sao lưu hệ điều hành đã được chọn; không hứa có đồng bộ khi chưa xây chức năng đó.
- **AC-08.2:** Xóa dữ liệu cá nhân yêu cầu xác nhận nêu rõ mục bị xóa. Hủy giữ nguyên dữ liệu; xác nhận xóa dấu trang, ghi chú/tô sáng nếu có và vị trí đọc, nhưng không xóa chính văn.
- **AC-08.3:** Rà soát bản phát hành không thấy ghi chú, chính văn, tham chiếu đang đọc hoặc truy vấn tìm kiếm trong log/analytics mặc định.

### US-09 — Tô sáng và ghi chú, tùy chọn

Là người học Kinh Thánh, tôi muốn ghi lại suy ngẫm riêng tại một câu hoặc đoạn.

- **AC-09.1:** Chọn một câu/dải câu liên tiếp trong cùng chương, thêm/đổi/xóa tô sáng; trạng thái giữ đúng sau khởi động lại và không sửa chính văn.
- **AC-09.2:** Tạo/sửa/xóa ghi chú offline; mở lại đúng nội dung sau khi đã báo lưu thành công. Hủy chỉnh sửa không thay bản đã lưu.
- **AC-09.3:** Nếu lưu lỗi, không đóng trình soạn thảo và không báo thành công; giữ nội dung chưa lưu trên màn hình để người dùng thử lại hoặc sao chép.
- **AC-09.4:** Ghi chú không công khai hoặc được chia sẻ kèm câu khi chưa có hành động chủ động của người dùng. Phát hành ghi chú kèm US-10 và mô tả giới hạn sao lưu.

### US-10 — Xuất/nhập sao lưu, tùy chọn

Là người có dữ liệu cá nhân, tôi muốn tạo bản sao và nhập lại khi chuyển thiết bị.

- **AC-10.1:** Xuất rồi nhập trên bản cài sạch phục hồi tương đương dấu trang, tô sáng, ghi chú và cài đặt có trong tệp; giữ mã bản dịch, tham chiếu và UUID.
- **AC-10.2:** Tệp có phiên bản định dạng, không gồm toàn văn Kinh Thánh. Trước xuất, ứng dụng thông báo tệp chứa dữ liệu riêng tư và cho người dùng chọn nơi lưu.
- **AC-10.3:** Trước nhập hiển thị số mục mới/trùng/xung đột và mục thiếu bản dịch. Bản sao giống nhau bỏ qua; cùng UUID khác nội dung giữ cả hai theo BR-10.
- **AC-10.4:** Tệp hỏng, không tương thích hoặc tham chiếu không hợp lệ được phát hiện trước khi ghi. Nhập thất bại/hủy không làm thay đổi dữ liệu hiện có; nhập lại cùng tệp không nhân bản các mục giống nhau.
- **AC-10.5:** Mục có bản dịch chưa cài vẫn được giữ và thông báo cần nội dung tương ứng; không đổi sang bản dịch khác. Đây là khôi phục thủ công, không phải đồng bộ tự động.

### US-11 — Chia sẻ có nguồn, tùy chọn

Là người đọc, tôi muốn chia sẻ đoạn Kinh Thánh kèm tham chiếu để người nhận biết nguồn.

- **AC-11.1:** Khi quyền trích dẫn đã được xác minh, chọn đoạn và chia sẻ tạo nội dung đúng chính văn, địa chỉ, mã bản dịch và thông tin nguồn được yêu cầu.
- **AC-11.2:** Nếu giấy phép đặt giới hạn, không xuất vượt giới hạn đã cấu hình; giải thích rõ khi thao tác không được hỗ trợ.
- **AC-11.3:** Xem trước chỉ chứa nội dung đã chọn; không kèm ghi chú cá nhân, dấu trang hay lịch sử đọc. Hủy bảng chia sẻ không thay đổi dữ liệu.

## 3. Điều kiện sẵn sàng đưa story vào phát triển

- Nhóm người dùng và giá trị cần tạo đã rõ; Must/Should cuối cùng được ghi nhận.
- Story có luồng, trạng thái rỗng/lỗi, tiêu chí nghiệm thu và dữ liệu mẫu được duyệt.
- Với nội dung: đã có nguồn, phiên bản, danh mục, bằng chứng quyền cho cách dùng và người duyệt.
- Với tìm kiếm: có tập truy vấn cùng kết quả mong đợi; với hiệu năng: có thiết bị và điều kiện đo.
- Kỹ thuật đã đánh giá khả thi, phụ thuộc và ước lượng; không gán thời hạn chỉ từ bản thảo.

## 4. Điều kiện hoàn thành và phát hành

- Tất cả Must đã chọn và NFR tương ứng đạt kiểm thử trên nền tảng/thiết bị đã chốt.
- Các luồng đọc, tìm, tiếp tục đọc, dấu trang và chữ lớn đã được kiểm thử offline trên thiết bị thực.
- Gói chính văn qua kiểm tra toàn bộ dữ liệu, duyệt mẫu hiển thị và duyệt thông tin quyền sử dụng.
- Không còn lỗi nghiêm trọng làm sai chính văn, mở sai câu, mất dữ liệu hoặc chặn tác vụ cốt lõi.
- Nâng cấp ứng dụng/gói nội dung giữ đúng tham chiếu cá nhân; gói hỏng không thay thế gói hợp lệ.
- Thông tin quyền riêng tư, backup và hỗ trợ phản ánh đúng hành vi thực tế.
- Nếu có ghi chú: US-10 hoàn thành, có thử xuất/nhập và xử lý xung đột.
- Có người chịu trách nhiệm hỗ trợ, duyệt sửa lỗi nội dung và phát hành bản sửa; chủ dự án đã xem kết quả UAT.

Chưa có ứng dụng để thực hiện các kiểm thử này. Các tiêu chí là đầu vào cho thiết kế, ước lượng và QA, không phải báo cáo kiểm thử đã đạt.
