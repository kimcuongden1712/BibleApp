# ADR-002 — Lưu dữ liệu cá nhân của lát cắt đầu

Ghi nhận: 26/10/2026. Trạng thái: **Accepted cho foundation**. Liên quan FR-05/09/10/15, NFR-04/08 và BR-02/08/09; không thay định nghĩa sản phẩm.

## Quyết định

Lưu JSON schema 1 trong vùng `noBackupFilesDir` riêng của Android bằng `android.util.AtomicFile`. File được namespace theo `editionId`; mỗi tham chiếu vẫn chứa book/chapter/verse và được gắn với ấn bản của file. Lưu dấu trang, vị trí, cỡ chữ, theme và tùy chọn tìm không dấu; không ghi query, chính văn hoặc bản soạn/email góp ý.

Mỗi transaction tạo candidate từ snapshot bền vững, ghi trên IO có mutex, rồi mới đổi trạng thái dấu trang/settings và thông báo thành công. Ghi lỗi giữ snapshot cũ và candidate để retry; thao tác scroll/onStop không được thay một transaction lỗi đang chờ. Đóng thông báo có thể hủy candidate chưa lưu, không báo đã lưu.

Không xóa/mapping tự động dấu trang có tham chiếu chưa nằm trong gói hiện tại; UI hiển thị chưa có nội dung và cho người dùng chủ động bỏ lưu. Vị trí không có trong fixture được giữ riêng để không mất tham chiếu cũ. File hỏng/schema không hiểu phải báo lỗi và ngăn ghi đè tự động; xóa dữ liệu phải qua xác nhận rõ.

`android:allowBackup=false`, `fullBackupContent=false` và data-extraction rules loại trừ cloud/D2D trên Android 12+; dữ liệu cá nhân nằm trong `noBackupFilesDir` vốn không tham gia backup. Không hứa phục hồi khi đổi máy/gỡ app. Không thêm INTERNET/micro/location/contacts cho phần đọc. Chưa có analytics hoặc backend. [Tài liệu Android](https://developer.android.com/identity/data/autobackup) giải thích vì sao chỉ dùng allowBackup không đủ để mô tả mọi kiểu chuyển thiết bị.

## Hệ quả và giới hạn

AtomicFile phù hợp state nhỏ của foundation và ít dependency. Không khẳng định đã đáp ứng mọi NFR lifecycle/hiệu năng hoặc quy mô đầy đủ. Khi cần dữ liệu lớn, migration hoặc nhiều loại personal item, xem lại Room/SQLite bằng ADR mới; không đổi định danh hoặc bỏ dữ liệu cũ. Native storage tests và device lifecycle/UAT là các lớp bằng chứng riêng.

Góp ý chỉ giữ draft trong phiên UI và chưa cấu hình transport. Địa chỉ nhận/retention chưa được chọn; không dùng email/endpoint suy đoán.
