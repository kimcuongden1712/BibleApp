# ADR-011 — Ký upload bằng khóa cục bộ ngoài repository

Ngày29/10/2026; D-29/CHG-015. Accepted implementation trong phạm vi chuẩn bị gói phát hành; chưa xác nhận upload certificate hoặc phê duyệt phát hành.

## Quyết định và lý do

- Giữ applicationId vn.ngoiloibible.app; debug vẫn .sample/0.1.0-dev/code5. Giá trị release truyền riêng khi build; không tăng phiên bản debug.
- Gradle chỉ cấu hình signingConfigs.upload khi có đầy đủ bốn biến môi trường BIBLEAPP_UPLOAD_KEYSTORE, BIBLEAPP_UPLOAD_STORE_PASSWORD, BIBLEAPP_UPLOAD_KEY_ALIAS, BIBLEAPP_UPLOAD_KEY_PASSWORD. Cấu hình thiếu bị từ chối; private keystore phải ở ngoài repository. Không fallback sang debug key cho release.
- Không có biến ký: tiếp tục cho build unsigned để kiểm kỹ thuật theo ADR-010; không được upload. Khóa chưa được cung cấp, agent không tạo một khóa mới thay khóa có thể đã đăng ký Console.
- Wrapper PowerShell hỏi mật khẩu qua secure prompt cục bộ, dùng environment trong process để Gradle ký; khôi phục environment trong finally. Mật khẩu không đưa vào CLI/file/log; vẫn tồn tại ngắn hạn trong process memory, không coi đây là kho bí mật hoặc bảo vệ trước process khác cùng quyền.
- Công cụ inspect AAB kiểm chữ ký JAR, certificate fingerprint, checksum corpus và từ chối unsigned/khóa debug đã biết. Vẫn cần đối chiếu fingerprint với upload certificate dự định đăng ký Console. Chữ ký hợp lệ không xác nhận quyền PDF hoặc duyệt chất lượng.
- Lựa chọn đề xuất khi thiết lập Play App Signing: Google quản lý app-signing key, chủ dự án giữ upload key riêng. Chưa thay lựa chọn trên Console.

## Kiểm chứng và giới hạn

[Hướng dẫn](../releases/1.0.0/upload-signing.md), [evidence](../../reports/releases/20261029-upload-preparation/summary.json). Không upload/publish, không sửa nội dung, không thêm permission/dependency hoặc dịch vụ donate. Signed bundle chưa chạy khi chưa có key/secret; test unsigned không chứng minh ký thành công.
