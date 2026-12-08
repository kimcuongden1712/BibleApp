# Nền tảng phát hành và lộ trình MVP

Ngày đối chiếu nguồn: 24/10/2026. Đề xuất PO/BA, chưa đăng ký tài khoản hoặc thanh toán dịch vụ.

## 1. Khuyến nghị

**Ưu tiên Android cho MVP đầu tiên**, với điều kiện nhóm người thử thực tế có điện thoại Android. Chi phí đăng ký kho thấp hơn và phù hợp mục tiêu bắt đầu gọn. Chưa chọn framework; cần cân nhắc kỹ năng đội phát triển, thiết bị kiểm thử và khả năng mở rộng iOS.

Không thể kết luận Android luôn duyệt nhanh hoặc dễ hơn iOS. Thời gian ra công khai phụ thuộc xác minh tài khoản, thử nghiệm bắt buộc và xét duyệt ứng dụng.

| Tiêu chí | Google Play — Android | App Store — iOS |
|---|---|---|
| Phí tài khoản tiêu chuẩn | 25 USD, trả một lần | 99 USD mỗi năm; giá nội tệ có thể khác theo khu vực |
| Ràng buộc thời gian đáng chú ý | Tài khoản cá nhân tạo sau 13/11/2023 cần thử nghiệm kín với tối thiểu 12 người duy trì opt-in liên tục ít nhất 14 ngày trước khi xin quyền production | Cần hoàn tất đăng ký và quy trình App Review; chưa có căn cứ cam kết ngày được duyệt |
| Phù hợp dự án | Điểm xuất phát đề xuất khi ưu tiên phí tài khoản thấp | Cân nhắc khi nhóm mục tiêu dùng iPhone hoặc đã có tài khoản/hạ tầng iOS |

Phí theo [Google Play Console](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) và [Apple Developer Program](https://developer.apple.com/programs/enroll/). Điều kiện thử nghiệm theo [Google Play: tài khoản cá nhân mới](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en).

Các số tiền chỉ là phí tài khoản tiêu chuẩn được công bố, chưa gồm thuế/chuyển đổi tiền, thiết bị, phát triển, tên miền hoặc các dịch vụ tùy chọn. Apple có chương trình miễn phí thành viên cho một số tổ chức đủ điều kiện; chưa xác định dự án có thuộc diện này hay không. Có thể kiểm tra khi đã rõ chủ thể phát hành.

## 2. Lộ trình theo điều kiện hoàn thành

| Giai đoạn | Phạm vi | Điều kiện chuyển bước |
|---|---|---|
| R0 — Chuẩn bị nội dung | Chuyển PDF một lần; TXT gốc, cấu trúc có nguồn trang, báo cáo kiểm tra | Nội dung có thể tra cứu theo sách/chương/câu; ngoại lệ được xử lý; xác định bản dịch, quyền sử dụng và người duyệt |
| R1 — Prototype đọc | Màn hình đọc, chọn đoạn, tìm chữ, chữ lớn, quay lại vị trí | Người thuộc nhóm mục tiêu hoàn thành tác vụ chính; đã chọn nền tảng và Must cuối cùng |
| R2 — MVP dùng thử | Đọc offline, tìm kiếm chữ, dấu trang, tùy chỉnh; không tài khoản | Tiêu chí Must và chất lượng đạt trên thiết bị thật; có người dùng thử và đầu mối hỗ trợ |
| R3 — Phát hành công khai | Tài khoản nhà phát triển, metadata, ảnh màn hình, chính sách dữ liệu và xét duyệt | Hoàn thành các yêu cầu kho, bao gồm thử nghiệm kín nếu áp dụng; bộ nội dung được duyệt |
| R4 — Quyết định mở rộng | Phân tích phản hồi, chọn một nhu cầu ưu tiên tiếp theo | Có bằng chứng người dùng cần và đủ khả năng duy trì tính năng |

Chưa cam kết số ngày hoặc ngân sách phát triển khi chưa biết chất lượng PDF, phạm vi sửa nội dung, năng lực kỹ thuật và tài khoản phát hành. Với Google Play cá nhân mới, thời gian thử nghiệm tối thiểu là phụ thuộc cần đưa vào kế hoạch sớm, không phải cam kết toàn bộ quá trình chỉ mất 14 ngày.

## 3. Các hướng sau MVP đã ghi nhận

| Nhu cầu | Bài toán cần khảo sát trước khi triển khai |
|---|---|
| Tìm bằng giọng nói | Người dùng đọc địa chỉ hay nói từ khóa? Tên sách tiếng Việt và biệt danh nào? Có cần offline? Cách sửa kết quả nhận dạng, quyền micro và dữ liệu âm thanh |
| Phát nội dung câu | Giọng tổng hợp hay audio có sẵn? Cần khớp đúng bản dịch/câu? Phát nền, điều khiển và tải offline; quyền sử dụng text/audio/TTS |
| Duy trì thói quen | Mục tiêu cá nhân, kế hoạch do ai duyệt, nhắc giờ tự chọn, đọc bù và cách ghi nhận hoàn thành mà không suy ra từ việc mở chương |

Mỗi hướng là một giả thuyết cần thử sau phản hồi MVP; chưa đưa vào nội dung quảng bá phiên bản đầu.
