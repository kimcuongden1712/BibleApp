# Đặc tả sản phẩm Ngôi lời: Bible Kinh Thánh

| Thuộc tính | Giá trị |
|---|---|
| Baseline yêu cầu | **NL-REQ-1.1 — 25/10/2026** |
| Trạng thái | **Đã chốt yêu cầu theo xác nhận cuối của chủ sản phẩm**; không phải nghiệm thu ứng dụng hoặc cho phép phát hành |
| Sản phẩm | BibleApp là tên dự án; **Ngôi lời: Bible Kinh Thánh** là tên hiển thị chính thức |
| Nền tảng MVP | Android; foundation đã chọn Kotlin/Compose, min SDK 26, compile/target SDK 36 theo [ADR-001](../decisions/ADR-001-native-android-foundation.md); ma trận thiết bị nghiệm thu MVP còn mở |
| Chủ thể quyết định sản phẩm | Chủ dự án / Product Owner |
| Phạm vi tài liệu | Nguồn chuẩn cho mục tiêu, phạm vi, FR, NFR, quy tắc nghiệp vụ và rủi ro sản phẩm |

Đọc cùng [baseline và bằng chứng xác nhận](../00-governance/baseline.md), [quy trình thay đổi](../00-governance/change-control.md), [bằng chứng nghiên cứu và quyết định](research-and-decisions.md), [backlog và tiêu chí nghiệm thu](../02-requirements/backlog.md). Tài liệu này mô tả sản phẩm cần xây dựng. Tình trạng đã làm và bằng chứng kiểm tra nằm ở [đặc tả kỹ thuật](../04-architecture/technical-specification.md) và [kiểm chứng](../06-quality/verification.md), tránh suy ra tính năng đã hoàn thành chỉ từ một yêu cầu có trong baseline.

## 1. Tầm nhìn, người dùng và giá trị

Ngôi lời giúp người Việt mở đúng đoạn Kinh Thánh, đọc thuận tiện hằng ngày và tiếp tục đọc ngay cả khi không có mạng. MVP tập trung vào việc đọc cá nhân và học Kinh Thánh cá nhân; nội dung chính văn đúng nguồn, điều hướng dễ hiểu và khả năng offline quan trọng hơn việc có nhiều tính năng.

Nhóm người dùng chính đã được chủ dự án xác nhận là **người Việt đọc và học Kinh Thánh cá nhân**. Chưa có nghiên cứu người dùng cuối để kết luận nhóm tuổi, hệ phái, tần suất đọc, thiết bị phổ biến hoặc các trở ngại xảy ra thường xuyên nhất. Người mới đọc, người lớn tuổi/cần hỗ trợ thị giác và người học chuyên sâu là các góc nhìn cần kiểm chứng, không phải những persona đã được nghiên cứu. Không suy diễn truyền thống nội dung từ tiếng Việt, từ “Bible” hoặc số sách quan sát được trong PDF.

Ba vấn đề đang được dùng để định hướng thiết kế là tìm nhanh địa chỉ sách–chương–câu, đọc thoải mái khi không có mạng, và quay lại đoạn đọc/dấu trang. Đây là giả thuyết về vấn đề của người dùng; bằng chứng hiện có là yêu cầu của chủ dự án và prototype, chưa phải phỏng vấn hoặc số liệu sử dụng thực tế.

| ID mục tiêu | Kết quả cần tạo | Bằng chứng/cách đánh giá |
|---|---|---|
| GOAL-001 | Đọc và tìm đúng đoạn tiếng Việt hằng ngày trên Android, kể cả lần mở đầu offline với gói lõi hợp lệ | FR-01, FR-03, FR-05–10; tác vụ trên thiết bị thật và tiêu chí US-01–07 |
| GOAL-002 | Nội dung có nguồn, được duyệt và không làm sai chính văn hoặc mất tham chiếu/dữ liệu đã lưu | FR-02, FR-04, FR-15–17; phê duyệt gói theo checksum, kiểm tra dữ liệu và vòng đời ứng dụng |
| GOAL-003 | Ra bản MVP đơn giản để học từ phản hồi, rồi mới chọn hướng mở rộng | FR-18–19; pilot, luồng góp ý và quyết định thay đổi có truy vết; không cam kết ngày khi phụ thuộc chưa được xử lý |

Các mục tiêu học hỏi của pilot giữ từ yêu cầu trước: nhóm 10 người, ít nhất 8/10 tự mở đoạn được giao, tìm đoạn và mở lại dấu trang; ít nhất 9/10 mở/tìm nội dung trong chế độ máy bay; sau bảy ngày hỏi lý do sử dụng hoặc bỏ dùng. Đây là **mục tiêu thiết kế vòng thử**, chưa phải kết quả, chưa có đường cơ sở retention và không đại diện thị trường. Tuyển người, sự đồng ý tham gia, thiết bị, bộ tác vụ và lịch thử cần được chuẩn bị trước khi thu dữ liệu. Không cần analytics để tiến hành vòng thử đầu.

## 2. Phạm vi MVP đã chốt

MVP Android gồm một bộ nội dung tiếng Việt chuẩn bị từ PDF của chủ dự án, vào đọc trực tiếp không tài khoản, chọn sách–chương–câu, chuyển chương, tiếp tục vị trí gần nhất, tìm địa chỉ/từ khóa tiếng Việt, dấu trang, tùy chỉnh hiển thị, thông tin dữ liệu cá nhân và xóa dữ liệu có xác nhận. Cài đặt bổ sung Góp ý và footer một câu Kinh Thánh ngẫu nhiên có địa chỉ. Gửi góp ý là chức năng cần mạng; đọc và các tác vụ lõi không phụ thuộc chức năng này.

Chuẩn bị nội dung là công việc nội bộ một lần cho nguồn đã cung cấp. Người đọc không phải nhập PDF hoặc cung cấp mật khẩu. Dữ liệu lõi dự kiến đi kèm bộ cài để bản cài sạch có thể đọc offline. Nếu quyền phân phối không cho phép cách đóng gói đó, phải mở một thay đổi có đánh giá tác động; không âm thầm đổi thành nội dung online rồi coi là đã đáp ứng offline.

**Ngoài MVP:** FR-11–14 về tô sáng cá nhân, ghi chú, xuất/nhập và chia sẻ; iOS; nhiều bản dịch/đối chiếu; tải thêm gói theo nhu cầu người đọc; tài khoản và đồng bộ đám mây; kế hoạch/chuỗi ngày/nhắc đọc; tìm bằng giọng nói; audio/TTS; cộng đồng/nhóm; AI giải thích; trang quản trị web; quảng cáo, thu phí, quyên góp hoặc mua trong ứng dụng. Các hướng này được giữ làm lựa chọn tương lai, chưa có cam kết phát hành. Việc câu đích được nhấn tạm thời khi điều hướng không phải tô sáng cá nhân được lưu.

Tên hiển thị chính thức giữ đúng **Ngôi lời: Bible Kinh Thánh**, thương hiệu ngắn **Ngôi lời**. “Bible” trong tên không có nghĩa MVP có nội dung tiếng Anh. Metadata quảng bá chỉ mô tả chức năng thật của bản phát hành; khả năng offline có thể thể hiện trong mô tả ngắn. Tên miền, nhãn hiệu, định danh gói và khả dụng tên trên kho chưa được xác minh/đăng ký. Các khảo sát tên trước đây là bằng chứng lịch sử trong [quyết định sản phẩm](research-and-decisions.md), không phải cam kết thứ hạng tìm kiếm.

## 3. Yêu cầu chức năng

Các ID FR-01–17 được giữ nguyên từ đặc tả trước. FR-18–19 bổ sung hai yêu cầu của chủ dự án đã có trong prototype 0.3. **M** là bắt buộc trong MVP; **S** là giữ cho giai đoạn sau, chưa đưa vào MVP. Mọi hàng thuộc baseline yêu cầu đã chốt; trạng thái triển khai native vẫn phải được kiểm chứng riêng.

| ID | Phạm vi | Yêu cầu | Nguồn/quyết định |
|---|---|---|---|
| FR-01 | M | Với gói lõi hợp lệ, mở lần đầu vào đọc trực tiếp; không yêu cầu đăng nhập, cấp quyền thông báo hoặc xác thực online trước khi đọc | C-04, A-03, D-06, D-17 |
| FR-02 | M | Gói nội dung duy trì tên/mã ấn bản, ngôn ngữ, phiên bản, nguồn, điều kiện và ghi nhận quyền, danh mục sách thực tế. Áp dụng ghi nhận theo giấy phép đã xác minh; không gán dữ kiện chưa biết. Không có mục **Nguồn Kinh Thánh** riêng trong Cài đặt, không có dòng metadata/trạng thái nội dung trong hộp xem/lưu câu được chọn | D-03, D-14, D-17; sửa phần giao diện của FR-02 cũ, không miễn điều kiện quyền |
| FR-03 | M | Chọn sách–chương–câu; mở đúng câu và cho người đọc nhận biết đích. Chuyển chương trước/sau theo thứ tự gói; không vượt đầu/cuối toàn bộ nội dung | GOAL-001, D-07, D-17 |
| FR-04 | M | Hiển thị đúng văn bản và cấu trúc của nguồn đã duyệt: số/nhãn câu, đoạn, tiêu đề và chú thích nếu nguồn có; phân biệt phần phụ với chính văn | C-05, D-03, D-12, D-17 |
| FR-05 | M | Lưu ấn bản, chương, câu neo gần nhất khi rời màn đọc hoặc đưa app về nền; mở lại đúng đoạn. Đổi cỡ chữ/xoay màn hình không làm mất câu neo | GOAL-001, D-17 |
| FR-06 | M | Với gói lõi hợp lệ, đọc, điều hướng, tìm kiếm, xem/thêm/xóa dấu trang và đổi hiển thị hoạt động trong chế độ máy bay, kể cả sau khi khởi động lại thiết bị | C-04, D-02, D-17 |
| FR-07 | M | Giải tham chiếu theo tên/biệt danh trong danh mục đã duyệt; địa chỉ sai giữ dữ liệu nhập và giải thích lỗi. Biệt danh mơ hồ yêu cầu chọn sách; không tự mở câu thay thế | D-07, D-17 |
| FR-08 | M | Tìm từ khóa trong bộ nội dung hiện tại theo BR-04–06; kết quả có địa chỉ, mã ấn bản và trích đoạn nguyên văn. Từ khớp được tô nền vàng và in đậm, giữ nguyên dấu/chữ hiển thị. Ô nhập có một nút X xóa nhanh khi có nội dung; xóa trả về gợi ý tìm kiếm. Khi truy vấn trống có tối đa3truy vấn đã tìm gần nhất lưu riêng trên máy, không có lịch sử thì ẩn gợi ý; chọn lịch sử điền ô và tìm thật. Lưu khi Enter/check hoặc mở kết quả, không ghi từng ký tự; X không xóa lịch sử. Mở kết quả rồi quay lại giữ truy vấn/vị trí danh sách | D-07, D-17, D-18, D-22, D-23 |
| FR-09 | M | Thêm/xóa dấu trang tại một câu; danh sách mở lại đúng ấn bản và câu; lưu lặp cùng tham chiếu không tạo bản sao. Chỉ báo thành công khi ghi được; có phản hồi lỗi và thử lại | GOAL-001–002, D-17 |
| FR-10 | M | Đổi cỡ chữ, sáng/tối/theo hệ thống; áp dụng và lưu lựa chọn qua các lần mở app. Nội dung/điều khiển dùng được ở cỡ chữ hỗ trợ | GOAL-001, D-17 |
| FR-11 | S, sau MVP | Tô sáng một câu/dải câu liên tiếp trong cùng chương; đổi/xóa màu và xem lại danh sách cá nhân | D-06, D-17; chưa chọn vào MVP |
| FR-12 | S, sau MVP | Tạo/sửa/xóa ghi chú riêng tư tại một câu/dải câu; chỉ báo lưu sau khi ghi thành công; giữ bản đang soạn nếu ghi lỗi | D-06, D-17; nếu chọn phải đi cùng FR-13 |
| FR-13 | S, sau MVP | Xuất/nhập dữ liệu cá nhân/cài đặt bằng tệp có phiên bản; xem trước nhập, xử lý trùng/xung đột theo BR-10–11, không ghi đè mất dữ liệu | D-06, D-17; chưa chọn vào MVP |
| FR-14 | S, sau MVP | Sao chép/chia sẻ chính văn đã chọn kèm địa chỉ, mã ấn bản và ghi nhận nguồn theo quyền; không tự kèm ghi chú/lịch sử cá nhân | D-03, D-17; chưa chọn vào MVP |
| FR-15 | M | Cài đặt có Hiển thị, Dữ liệu cá nhân, Góp ý, Về Ngôi lời và Xóa dữ liệu cá nhân. Giải thích lưu cục bộ, giới hạn khôi phục và chính sách backup đã chọn. Xóa cần xác nhận, mô tả hậu quả và không xóa chính văn | D-06, D-14–15, D-17 |
| FR-16 | M | Không kích hoạt gói nội dung thiếu, hỏng hoặc không tương thích. Khi thay/cập nhật gói thất bại, giữ gói hợp lệ và dữ liệu cá nhân; hướng dẫn phục hồi. Không tự gắn tham chiếu cũ sang câu khác khi không có ánh xạ đã duyệt | GOAL-002, D-12, D-17 |
| FR-17 | M, nội bộ | Chuyển PDF một lần thành TXT và dữ liệu cấu trúc có trang nguồn, manifest/checksum và báo cáo ngoại lệ. Chỉ gói được người phụ trách duyệt mới được đóng vào bản phát hành | C-05, D-03, D-12, D-17 |
| FR-18 | M | Từ Cài đặt mở mục Góp ý chỉ hiển thị: “Cảm ơn bạn đã góp ý, mọi chi tiết có thể gửi mail về địa chỉ anhtt.coder@gmail.com”. Không form, ô nhập, nút gửi, tự mở mail app, truyền payload hoặc yêu cầu mạng; người dùng tự liên hệ qua email bên ngoài nếu muốn | D-27 thay D-19/D-24 về form/transport; FR-18 giữ ID |
| FR-19 | M | Footer Cài đặt có nguyên văn một câu Kinh Thánh ngẫu nhiên cùng tên sách, chương và số/nhãn câu khớp nội dung. Mỗi lần chuyển từ tab khác vào Cài đặt chọn câu khác lần vừa hiển thị nếu pool có nhiều đơn vị; giữ nguyên khi đang ở Cài đặt, mở/đóng sheet, đổi chữ/theme hoặc chạm lại tab hiện tại. Không cần mạng | D-18 thay cadence theo phiên ở D-15/D-17; không phải câu trong ngày |

FR-02 không tự tạo một trang nguồn mới thay cho mục đã bỏ. Khi đã xác định giấy phép, vị trí/cách ghi nhận bắt buộc theo giấy phép phải được kiểm tra với UX và điều kiện phát hành. Nếu điều kiện đó buộc thay giao diện đã chốt, ghi nhận thay đổi có truy vết trước khi áp dụng. Dòng metadata ở kết quả tìm kiếm theo FR-08 được phân biệt với dòng đã yêu cầu bỏ trong hộp xem/lưu câu.

D-27 ngày29/10/2026 thay phạm vi Góp ý bằng thông tin liên hệ tĩnh. Bản form và luồng gửi trước đây giữ trong snapshot docs1.1.8; không dùng mẫu HTML/Figma cũ làm yêu cầu hiện hành. Email liên hệ công khai đã được PO xác nhận. Thư người dùng tự gửi bên ngoài app thuộc quy trình hỗ trợ riêng; retention/chủ thể pháp lý còn cần hoàn tất trong policy.

## 4. Quy tắc nghiệp vụ

| ID | Quy tắc |
|---|---|
| BR-01 | Danh mục, thứ tự sách, số chương/câu và cách đánh số đi theo bộ nội dung. Không cố định một danh mục cho mọi truyền thống hoặc ấn bản |
| BR-02 | Tham chiếu đã lưu gắn với mã ấn bản, hệ tham chiếu, mã sách ổn định, câu/dải câu và phiên bản gói để truy vết; không dùng vị trí danh sách làm định danh |
| BR-03 | Cùng tên sách–chương–câu giữa hai ấn bản chưa chứng minh cùng đoạn. Chỉ đối chiếu bằng ánh xạ đã duyệt; biểu diễn rõ trường hợp thiếu/gộp/tách câu |
| BR-04 | Chính văn giữ nguyên nguồn đã duyệt. Hiệu đính có nguồn/quyết định được ghi thành lớp correction riêng, có trước/sau và vị trí nguồn, không sửa raw. Chuẩn hóa Unicode/bỏ dấu chỉ dùng cho tìm kiếm và ánh xạ vùng tô sáng; không dùng để thay chữ hiển thị |
| BR-05 | Tìm từ khóa không phân biệt hoa/thường, chuẩn hóa NFC; mặc định hỗ trợ không dấu gồm đ→d. Tách truy vấn theo khoảng trắng; mỗi kết quả là một câu chứa đủ từ khóa như từ hoàn chỉnh, không bắt buộc đúng thứ tự. Ưu tiên nhóm chứa toàn cụm liền nhau/đúng thứ tự, coi xuống dòng/khoảng trắng là phân cách; trong mỗi nhóm giữ thứ tự sách–chương–câu. Không loại kết quả chỉ vì từ không liền nhau; không tìm ngữ nghĩa hoặc ghép qua hai câu |
| BR-06 | Kết quả theo thứ tự sách–chương–câu trong gói. Biệt danh lấy từ danh mục đã duyệt; trường hợp mơ hồ yêu cầu chọn. Bộ ví dụ có/không dấu là cơ sở nghiệm thu |
| BR-07 | Sẵn sàng offline đòi hỏi dữ liệu đủ, toàn vẹn, có quyền và đọc thử thành công. Đã mở một lần online không chứng minh đã có gói offline |
| BR-08 | Chỉ thay gói đang dùng sau khi kiểm tra thành công. Nếu đổi tham chiếu mà không có ánh xạ, giữ mục cá nhân và đánh dấu cần xử lý; không tự gắn sang câu khác |
| BR-09 | Dữ liệu cá nhân cốt lõi lưu cục bộ, không hứa tự khôi phục khi đổi máy. Chốt backup hệ điều hành trước khi tuyên bố dữ liệu chỉ nằm trên thiết bị. D-27: app chỉ hiển thị email liên hệ, không có luồng gửi hoặc thu thập góp ý; thư bên ngoài do người dùng tự soạn |
| BR-10 | Nếu sau này có xuất/nhập: cùng UUID/cùng dữ liệu thì bỏ qua; cùng UUID/khác dữ liệu giữ cả hai, bản nhập có UUID mới và đánh dấu xung đột. Nhập không xóa/ghi đè dữ liệu hiện có; kiểm tra hoàn tất trước khi ghi |
| BR-11 | Tệp backup mặc định không chứa toàn văn Kinh Thánh, chỉ dữ liệu cá nhân và tham chiếu. Giữ mục thiếu ấn bản tương ứng và báo cần nội dung; không tự chuyển ấn bản |
| BR-12 | Không ghi chính văn, ghi chú, từ tìm kiếm hoặc tham chiếu đang đọc vào log/analytics mặc định. Không tự gửi báo lỗi nội dung hoặc đính kèm lịch sử/dữ liệu riêng tư. D-27 bỏ luồng góp ý trong app; người dùng tự liên hệ ngoài app |
| BR-13 | Mở chương không đồng nghĩa đã đọc xong. Nếu có kế hoạch đọc sau MVP, người dùng đánh dấu hoàn thành theo quy tắc riêng đã được khảo sát |

BR-09 được làm rõ cho Góp ý, giữ quyết định dữ liệu đọc cục bộ. BR-10–11 và phần kế hoạch đọc của BR-13 là quy tắc điều kiện cho tương lai, không đưa các tính năng đó vào MVP.

## 5. Yêu cầu phi chức năng

Các ngưỡng dưới đây giữ từ đặc tả trước làm mục tiêu nghiệm thu NL-REQ-1.0. Chưa có đo đạc trên app native để tuyên bố đạt. Trước khi chạy nghiệm thu, ghi rõ thiết bị Android phổ thông chuẩn, OS, bản build phát hành, phiên bản/checksum gói và điều kiện đo. OS tối thiểu/thiết bị chưa chốt là phụ thuộc kỹ thuật cần giải quyết, không phải bằng chứng ngưỡng đã đạt.

| ID | Điều kiện cần đạt | Phương pháp nghiệm thu |
|---|---|---|
| NFR-01 | Từ app đã tắt đến đọc được: p95 ≤ 2 giây | 30 lượt/thiết bị chuẩn, build phát hành offline với gói lõi; tách thời gian cài đặt khỏi khởi động |
| NFR-02 | Chuyển chương p95 ≤ 500 ms; tìm kiếm p95 ≤ 1 giây | 30 lượt/tác vụ/thiết bị, đủ gói lõi và 1.000 dấu trang; công bố tập truy vấn |
| NFR-03 | 100% đơn vị nội dung khớp nguồn chuẩn sau phép chuyển đổi được duyệt | So sánh toàn bộ gói; duyệt mẫu bố cục, thơ, chú thích và ngoại lệ; không áp tổng câu của một nguồn khác |
| NFR-04 | Không mất dữ liệu đã báo lưu thành công trong bộ thử vòng đời | Lưu → nền → đóng cưỡng bức → mở lại → nâng cấp; kiểm tra dấu trang/vị trí đọc và ghi chú nếu sau này được chọn |
| NFR-05 | Đọc và tác vụ chính dùng được ở font hệ thống 200%, với trình đọc màn hình | Không che/cắt nội dung/nút, nhãn và thứ tự focus hợp lý, thông báo lỗi rõ; trạng thái không chỉ nhờ màu |
| NFR-06 | Đọc không cần quyền danh bạ/vị trí/micro; không log dữ liệu đọc/ghi chú mặc định | Rà soát quyền, log, lưu lượng mạng và cấu hình backup của bản phát hành; gửi góp ý theo dữ liệu người dùng đã chọn |
| NFR-07 | Gói hỏng/cập nhật thất bại không phá gói hợp lệ hoặc dữ liệu cá nhân | Thử thiếu/sai phiên bản, hết dung lượng, dừng giữa cập nhật; kiểm tra trước kích hoạt và kiểm tra phục hồi |
| NFR-08 | Dữ liệu cá nhân cục bộ ở vùng riêng của app; xóa không xóa chính văn; backup minh bạch | Kiểm tra lưu trữ/cấu hình backup và phạm vi xóa; nếu có xuất sau MVP, cảnh báo dữ liệu riêng tư trước lưu/chia sẻ |

Không thêm tỷ lệ crash, RAM, kích thước bộ cài, thời gian phản hồi dịch vụ góp ý hoặc chỉ tiêu retention thành số cam kết khi chưa có phép đo/điều kiện. Kiểm tra browser với chữ 40 px không thay nghiệm thu font hệ thống 200% hoặc TalkBack trên thiết bị thật.

## 6. Nội dung, offline, dữ liệu và quyền riêng tư

Nguồn đầu vào là PDF do chủ dự án cung cấp. Đầu ra trích xuất toàn bộ và bản cấu trúc nháp đã có; chúng chưa phải bộ chính văn phát hành được duyệt. Phải xác minh ấn bản, người duyệt, phạm vi phần nhiều ngôn ngữ, ranh giới câu/tiêu đề/chú thích và quyền trích xuất, lập chỉ mục, đóng gói, phân phối offline trước khi nghiệm thu gói. Quyền văn bản không mặc nhiên bao gồm audio/TTS. Xem [chuẩn bị nội dung](../04-architecture/content-preparation.md).

Mô hình nghiệp vụ cần quản lý ấn bản, gói nội dung có phiên bản/checksum, sách, chương, đơn vị câu, tiêu đề/chú thích có nguồn, dấu trang, vị trí đọc, cài đặt và bản soạn góp ý trong phiên. Đây không phải lựa chọn database/framework. Các khối dữ liệu cốt lõi và luồng tích hợp được mô tả ở [đặc tả kỹ thuật](../04-architecture/technical-specification.md).

Không yêu cầu tài khoản. Người đọc biết dữ liệu nào nằm trên máy và giới hạn mất dữ liệu khi gỡ app/đổi máy. OS backup phải được chốt và mô tả đúng; không hứa đồng bộ. Email góp ý bắt buộc theo D-24; chỉ thu dữ liệu cần tiếp nhận/phản hồi. Trước triển khai gửi thật phải có nơi nhận, người xử lý và chính sách lưu giữ phù hợp; chưa có chứng cứ các cấu hình này đã được vận hành.

## 7. Rủi ro và phụ thuộc còn phải xử lý

Giữ nguyên ID R-01–06 để bảo toàn truy vết. Việc yêu cầu được chốt không xóa các rủi ro triển khai/phát hành.

| ID | Rủi ro | Hướng xử lý/điều kiện |
|---|---|---|
| R-01 | Chưa có bằng chứng quyền phân phối offline, tìm kiếm và trích dẫn | Xác minh/lưu bằng chứng theo ấn bản và cách dùng; không phát hành nội dung chưa có quyền |
| R-02 | Ấn bản, danh mục/cách gọi sách và truyền thống nội dung chưa được người chịu trách nhiệm xác nhận | Chỉ định người duyệt; chốt ấn bản/danh mục/biệt danh từ nguồn |
| R-03 | Sai/mất chính văn hoặc cấu trúc khi chuyển PDF | Xử lý ngoại lệ, hiệu đính và duyệt phiên bản cụ thể; kiểm tra toàn bộ dữ liệu |
| R-04 | Phạm vi/năng lực/ngân sách không khớp mục tiêu ra sớm | Giữ MVP đã chốt; ước lượng theo phụ thuộc; mọi mở rộng đi qua quản lý thay đổi |
| R-05 | Mất dữ liệu khi đổi máy/gỡ app; kỳ vọng backup khác thực tế | Chốt cấu hình OS backup, mô tả giới hạn; nếu sau này có ghi chú, triển khai cùng xuất/nhập |
| R-06 | Chưa có người vận hành, tiếp nhận góp ý và duyệt sửa nội dung | Chỉ định đầu mối hỗ trợ/nội dung/phát hành; cấu hình nhận góp ý, quyền truy cập và lưu giữ trước bật gửi thật |

Framework/minSDK và backup đã có ADR-001/002. Thiết bị nghiệm thu, schema gói release và dịch vụ góp ý còn mở. Chúng không cho phép tự thay đổi phạm vi sản phẩm. Theo [lộ trình](../05-delivery/platform-and-roadmap.md), chưa có release công khai, tài khoản phát hành hoặc mốc ngày được chứng minh hoàn thành.

## 8. Nghiệm thu và thay đổi về sau

Tiêu chí quan sát được của từng story nằm duy nhất trong [backlog](../02-requirements/backlog.md). Đối chiếu UX ở [đặc tả UX/UI](../03-ux-ui/ux-specification.md), bằng chứng test ở [kiểm chứng](../06-quality/verification.md), phản hồi/thay đổi ở [sổ phản hồi](../07-feedback/feedback-and-changes.md). Không sao chép FR thành một định nghĩa khác trong thiết kế hoặc mã nguồn.

NL-REQ-1.1 kế thừa baseline1.0 do chủ sản phẩm chốt và delta D-18 được yêu cầu trực tiếp, không phải trạng thái “đã lập trình”, “đã kiểm thử đạt” hoặc “được phép phát hành”. Mọi thay đổi vật chất sau baseline phải ghi nguồn/lý do, tác động đến FR–US–AC–UX–kiến trúc–test–release, quyết định của chủ sản phẩm và bằng chứng xác minh theo [quản lý thay đổi](../00-governance/change-control.md).

D-23: danh mục mã sách đã được PO duyệt tại [book-abbreviations.csv](../02-requirements/book-abbreviations.csv), đủ66sách. FR-03/07 dùng mã trong tìm địa chỉ/chọn đoạn; mọi nhãn tên sách do UI sinh hiển thị Tên sách (MÃ), gồm Đọc/picker/kết quả/Đã lưu/sheet/footer/lỗi có tên sách. Giữ nguyên tên/IDs và text corpus; không sửa nội dung câu hoặc lời About do PO cung cấp. Alias cũ được giữ.

## Hồ sơ phát hành ban đầu — D-26

PO chốt tên developer hiển thị Dev7Jobs, người dùng mục tiêu18+, phát hành đầu tại Việt Nam. Không tự xác nhận tên pháp lý/IARC hoặc thêm age gate. Scope tính năng và chính văn PDF giữ nguyên trừ D-27. [Hồ sơ release](../releases/1.0.0/README.md).
