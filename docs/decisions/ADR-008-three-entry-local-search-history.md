# ADR-008 — Lịch sử tìm kiếm local tối đa3mục

Ngày26/10/2026. Status: Implemented in source, Android NOT_RUN. Nguồn PO D-23/CHG-010; tiếp tục ADR-002, không thêm service/dependency.

Thêm trường tùy chọn searchHistory vào PersonalState schema1, cùng AtomicFile/noBackupFilesDir theo edition. File schema1 cũ thiếu trường đọc thành danh sách rỗng, giữ nguyên bookmarks/position/preferences. Chỉ ghi tối đa3mục đã hoàn tất, mới nhất trước; không có danh sách đầy đủ ẩn ở file khác. Không lưu typed prefixes. Enter/IME Search/Done, mở kết quả hoặc chọn lịch sử commit cùng cơ chế mutex/AtomicFile, chỉ cập nhật state sau ghi thành công; lỗi dùng retry chung. X chỉ đổi query, không xóa history. Clear personal data xóa cả history và copy xác nhận phải nói rõ.

SearchHistory chuẩn hóa khoảng trắng và Unicode/hoa thường để chống trùng; truy vấn khác dấu không tự gộp vì chế độ giữ dấu có thể khác kết quả. Không lưu rỗng; ghi lại một truy vấn đưa lên đầu. Read/write từ chối field không hợp lệ hoặc hơn3mục thay vì tự overwrite dữ liệu lỗi. Lịch sử chỉ ở máy, không gửi đến feedback service, không analytics/sync. Gỡ app hoặc xóa dữ liệu sẽ mất lịch sử.

Không thêm database chỉ để lưu3string. Không ghi lịch sử sau mỗi ký tự vì sẽ chứa chuỗi nhập dở và gây nhiều lần ghi. JVM test xác minh cap/dedup/ranking/aliases; native test source thêm round-trip/legacy nhưng chưa chạy theo lệnh không build. Đây không phải bằng chứng migration/IME đã chạy trên Android; xem [evidence](../06-quality/search-enhancements.md).
