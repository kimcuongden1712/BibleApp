# Giải pháp tiếp nhận góp ý — đề xuất chờ lựa chọn vận hành

Ngày26/10/2026. **Historical proposal; Apps Script được chuẩn bị theo ADR-006/D-19, chưa kích hoạt bên ngoài.** Nguồn: PO yêu cầu nêu giải pháp hoàn thiện Góp ý. Yêu cầu có thẩm quyền vẫn là FR-18 và US-12/AC-12.*; tài liệu này không tự thay tiêu chí gửi thật bằng mở ứng dụng email.

## Khuyến nghị

Dùng một HTTPS API nhỏ, ví dụ Cloudflare Workers + D1: app gửi góp ý, server ghi thành công rồi trả mã tiếp nhận. Chủ ứng dụng xem/lọc trạng thái qua trang quản trị có đăng nhập. Có thể bổ sung thông báo email cho người phụ trách ở bước sau; không gửi email tự động cho người góp ý khi chưa chọn chính sách.

Phương án phù hợp việc không cần tài khoản đọc và lượng góp ý MVP dự kiến nhỏ, nhưng chưa có số liệu tải thực tế. Cloudflare có hạn mức miễn phí; phải kiểm tra tài khoản, quota và chi phí trước cấu hình. Nguồn chính thức kiểm tra26/10/2026: [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/), [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/). Không coi miễn phí là bảo đảm vận hành vô hạn.

## Luồng và hợp đồng đề xuất

1. App kiểm tra ba loại,10–2.000 ký tự và email tùy chọn như AC hiện hành; người dùng chủ động bấm Gửi.
2. `POST /v1/feedback` qua HTTPS với `requestId` UUID, `category`, `message`, `email` nếu tự nhập. Không đính kèm lịch sử đọc, câu đang mở, tìm kiếm, screenshot hoặc định danh người dùng.
3. API kiểm tra lại payload, giới hạn kích thước/tần suất và ghi transaction. Trả `201 {id, receivedAt}` sau commit; retry cùng requestId/cùng payload trả cùng mã tiếp nhận. Cùng ID nhưng payload khác trả409 để không ghi nhầm/trùng.
4. App chỉ báo Đã tiếp nhận khi có response hợp lệ. Timeout/mất mạng/429/5xx giữ draft và ID cũ, hiển thị chưa gửi được, cho thử lại chủ động; không có hàng đợi gửi nền tự động.
5. Sau lỗi, người dùng có thể trở về đọc offline. Server chống abuse không yêu cầu quyền micro hoặc tài khoản đọc. Không đặt secret quản trị/khóa database trong APK.

Server lưu tối thiểu mã tiếp nhận, loại/nội dung/email tự nhập, thời điểm, trạng thái xử lý. Trang quản trị bảo vệ bằng xác thực/role và có tìm/lọc, đánh dấu đã xem/đang xử lý/đã giải quyết, xóa theo policy. Retention, nơi lưu, người có quyền xem và quy trình phản hồi chưa được PO chọn; không tự đặt thời hạn hoặc cam kết privacy production.

## Phương án email tạm thời

Chi phí vận hành thấp nhất là mở ứng dụng email đã cài bằng Android `ACTION_SENDTO` với `mailto:`; người dùng xem và tự bấm gửi. [Android common intents](https://developer.android.com/guide/components/intents-common) mô tả cơ chế này. Cần địa chỉ nhận và xử lý máy không có mail app. App không xác nhận email đã gửi/đã tới nơi, nên không được ghi FR-18/AC-12.4 đạt; chỉ dùng như kênh tạm nếu PO chọn thay đổi phạm vi/UX phù hợp.

## Điều cần chốt và kiểm chứng trước bật gửi thật

- Tài khoản/dịch vụ triển khai, người vận hành/hộp thư nhận, quyền quản trị, retention/privacy và ngân sách/quota. Chưa có các giá trị này trong workspace.
- Kiểm thử API commit/receipt, payload xấu, idempotency, timeout sau commit,429/5xx, không gửi trùng; Android offline/khôi phục/manual retry/draft/cancel.
- Chỉ thêm quyền INTERNET và cấu hình endpoint khi kết nối đã được chọn; chứng minh đọc/tìm/lưu không phụ thuộc server. APK hiện chưa kết nối dịch vụ này và không báo thành công giả.

Khi PO chọn phương án, ghi ADR triển khai và CHG nối FR-18→US-12→F-09→component→TEST→release. Không tạo tài khoản, deploy hoặc gửi nội dung ra ngoài chỉ bằng tài liệu đề xuất này.

## Cập nhật D-19

PO chọn hộp thư anhtt.coder@gmail.com và tự tổng hợp, không cần dashboard/database. Phương án Cloudflare/D1 trên được giữ như lựa chọn trước, không phải kiến trúc hiện đang chuẩn bị. Xem [ADR-006](../decisions/ADR-006-feedback-email-apps-script.md) và [kích hoạt Apps Script](../../backend/feedback-apps-script/README.md).
