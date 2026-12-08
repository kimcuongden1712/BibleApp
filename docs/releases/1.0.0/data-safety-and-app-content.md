# Data safety và App content — bản chuẩn bị

Ngày29/10/2026. D-27 đã thay form gửi trong app bằng thông tin liên hệ tĩnh. Đây là worksheet chờ đối chiếu **AAB được upload**, không phải form đã nộp. Bản APK cũ có form dùng luồng khác; không dùng khai báo mới để mô tả sai bản cũ đang được phân phối trên Play nếu có.

## Data safety dự kiến cho bản contact-only

| Câu hỏi | Câu trả lời dự kiến | Căn cứ / giới hạn |
|---|---|---|
| Có thu thập hoặc chia sẻ dữ liệu qua app? | Dự kiến No, chỉ sau khi kiểm release và SDK | Không form, submit pipeline hoặc INTERNET trong main manifest; dữ liệu đọc local. Chưa có AAB/network observation để chứng nhận tuyệt đối |
| Email người dùng/nội dung góp ý | Không được app thu thập trong phiên bản này | Chỉ hiển thị địa chỉ công khai; không mailto/deep link/action chuyển payload. Thư người dùng tự soạn ngoài app là luồng hỗ trợ riêng, cần mô tả trong policy |
| Lịch sử đọc/tìm, dấu trang | Không khai collection off-device nếu đúng như source/release | Tối đa3history lưu local; không tự gắn nhãn analytics |
| Device IDs/location/contacts/audio | Không thấy truy cập hoặc collection trong main source/quyền | Kiểm merged release manifest và dependencies trước khi xác nhận |
| Encryption in transit / deletion / optional fields | Theo nhánh câu hỏi thật trên Console | Không đánh tất cả Yes khi nhánh không áp dụng; app không có truyền tải nhưng mail ngoài app do dịch vụ khác xử lý |
| Account deletion | Không tạo tài khoản trong app | Không cần dựng tính năng xóa tài khoản chỉ để điền form; vẫn có liên hệ xử lý thư hỗ trợ |

[Google Data safety](https://support.google.com/googleplay/android-developer/answer/10787469) định nghĩa collection theo dữ liệu truyền khỏi thiết bị và yêu cầu xét cả SDK. App chỉ có internal testing có ngoại lệ về form; closed/open/production phải hoàn tất theo Console. Quyết định bỏ form giúp đơn giản hóa luồng app, không thay trách nhiệm xử lý email hỗ trợ hoặc bảo đảm Google tự duyệt.

## App content / listing

| Mục | Giá trị dự kiến / hành động |
|---|---|
| Developer name | Dev7Jobs, PO đã chốt; legal identity lấy đúng hồ sơ đã xác minh |
| Target audience | 18 years and older, PO đã chốt; không tự thêm age gate hoặc ép kết quả IARC18+ |
| Quốc gia | Việt Nam, PO đã chốt; kiểm cả track testing và production |
| Ads | No theo code hiện tại, xác nhận lại release |
| App access | Không yêu cầu login, subscription hoặc tài khoản để đọc; hướng dẫn reviewer ở listing |
| IARC | Điền trung thực theo toàn bộ nội dung; kết quả do rating authorities, chưa dự đoán |
| Health / Financial | Chọn không có tính năng liên quan nếu release giữ scope; hoàn tất form Console yêu cầu |
| Government / News / AI / UGC | Không có chức năng tương ứng theo scope; không khai affiliate/chứng nhận chưa có |
| Privacy Policy | Bản local đã soạn; URL public và in-app link chưa có, chưa thể đánh completed |
| Console identity/phone/device | Theo trạng thái thật của tài khoản; PO báo identity đang chờ; account type chưa xác nhận |
| Closed test | Nếu là tài khoản cá nhân mới: kiểm yêu cầu12opt-in liên tục14ngày và xin production access; không tính từ ngày thanh toán |

Nguồn chính thức: [App content](https://support.google.com/googleplay/android-developer/answer/9859455), [target audience](https://support.google.com/googleplay/android-developer/answer/9867159), [testing](https://support.google.com/googleplay/android-developer/answer/14151465). Đã kiểm tra chính sách liên quan29/10/2026; kiểm lại khi submit.
