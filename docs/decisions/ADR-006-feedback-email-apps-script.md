# ADR-006 — Góp ý gửi email qua Apps Script

Ngày26/10/2026. **Accepted — lựa chọn triển khai chuẩn bị trong nhiệm vụ coding; activation Google còn chờ chủ tài khoản.** FR-18/US-12 giữ ý nghĩa gửi trong app; form đã được PO duyệt. PO xác định địa chỉ nhận **anhtt.coder@gmail.com**, không có hosting/API/email service; người vận hành tự tổng hợp mail, không cần dashboard/ticket database.

Chuẩn bị Google Apps Script web app + MailApp để tránh yêu cầu thuê hosting/tên miền, API key hoặc nhúng mật khẩu trong APK. Android gửi payload tối thiểu qua HTTPS sau bấm Gửi; backend cố định người nhận, Reply-To tùy chọn, quota20/ngày, UUID/hash chống trùng24giờ và receipt đúng yêu cầu. API không đọc Gmail. Retention metadata tạm chỉ phục vụ chống trùng; thư nhận được do PO quản lý, chính sách lưu mail trước public release vẫn cần chốt.

Lựa chọn kỹ thuật này không được ghi thành PO đã triển khai/cấp OAuth hoặc duyệt từng chính sách nhà cung cấp. API hiện chưa có URL thật; không gửi mail thật bằng test. Bộ nhớ phiên giữ draft, retry dùng UUID cũ, không tự xếp hàng nền. Form chỉ cập nhật trạng thái gửi/lỗi/receipt, không đổi các trường đã duyệt.

Public endpoint/URL không phải secret; cố định mailbox không biến relay thành dịch vụ gửi tùy ý. Giới hạn toàn cục chỉ giảm abuse, có thể bị cạn quota. Backend Google được cấp quyền gửi mail nên việc đăng nhập/cho phép/Deploy phải do chủ tài khoản thực hiện. [Bộ code/hướng dẫn](../../backend/feedback-apps-script/README.md) là artifact có thể review trước bước đó.

Cloudflare+D1 proposal trước được giữ như phương án thay thế, chưa triển khai. Không có database góp ý mới hoặc dashboard trong phương án email hiện tại. [Google web app](https://developers.google.com/apps-script/guides/web), [MailApp](https://developers.google.com/apps-script/reference/mail/mail-app), [quota](https://developers.google.com/apps-script/guides/services/quotas), [redirect ContentService](https://developers.google.com/apps-script/guides/content) được kiểm tra26/10/2026.

## Bổ sung D-24 /26-10-2026

PO nay yêu cầu email bắt buộc, thay Reply-To tùy chọn ở quyết định trước; To cố định không đổi. Code.gs/core/UI đều chặn empty/invalid. GET hiện hành trả HTML missing doGet; source có doGet/doPost nhưng chưa được triển khai vào tài khoản vận hành. Cần cập nhật đúng version deployment, không chỉ sửa app. Không POST/live mail hoặc công bố dịch vụ ready. Xem [recovery](../../backend/feedback-apps-script/README.md).
