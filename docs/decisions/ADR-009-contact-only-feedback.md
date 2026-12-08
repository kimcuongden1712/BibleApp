# ADR-009 — Góp ý chỉ hiển thị địa chỉ liên hệ

Ngày29/10/2026. Accepted trong phạm vi nhiệm vụ PO; nguồn D-27/CHG-013. Thay ADR-006 cho bản Android mới; giữ ADR-006/backend và report cũ làm lịch sử, không tự sửa dịch vụ đã triển khai.

PO bỏ form và gửi góp ý, yêu cầu exact copy: “Cảm ơn bạn đã góp ý, mọi chi tiết có thể gửi mail về địa chỉ anhtt.coder@gmail.com”. Giải pháp: InformationSheet với text và đóng; không có input/mailto/Intent/email app/deep link hoặc tự gửi. Xóa draft và submit pipeline khỏi mainUI/ViewModel/AppAction; bỏ endpointBuildConfig và quyềnINTERNET. Transport cũ chỉ nằm androidTest, không trong mainAPK. Không thêm SDK hoặc dependency mới.

Hệ quả: Data safety của candidate cần đánh giá theo local-only/contact-only; không tự coi policy/hosting/mailretention đã duyệt. APK cũ đã giao vẫn có form; endpoint Apps Script có thể vẫn hoạt động, chỉ chủ tài khoản thay vận hành bên ngoài khi cần. Dữ liệu đọc/corpus/edition/version không đổi. Legacy core Feedback models không nối UI, tests giữ để bảo toàn lịch sử; không đại diện tính năng hiện hành.

Kiểm chứng: build/debug lint, Android tests exactcopy/noinputs/noSend/close/installedpermission, mergedmanifest khôngINTERNET và classGateway vắng khỏi mainAPK. [Evidence](../../reports/releases/20261029-preparation/summary.json). Không chứng nhận publicrelease; releaseguard còn giữ do gói nội dung chưa duyệt/quyền chưa xác minh.
