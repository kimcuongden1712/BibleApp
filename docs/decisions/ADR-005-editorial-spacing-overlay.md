# ADR-005 — Hiệu đính khoảng trắng có vị trí nguồn

Ngày26/10/2026. **Accepted — quyết định triển khai theo yêu cầu PO kiểm tra/sửa lỗi chữ bị tách trong PDF, xác nhận mẫu Khải Huyền1:7.** Phạm vi FR-04/17, BR-04; không duyệt toàn văn, thay bản dịch hoặc sửa nội dung giáo nghĩa.

Khải Huyền1:7 ở trang2388/dòng19 của bản trích đã có `s ẽ` và `đ ến`; runtime cũ giữ nguyên chuỗi đó. Đây là lỗi khoảng trắng đã nằm ở lớp text đầu vào, không phải Compose tự chèn khoảng trắng. Chưa mở/render lại PDF để phân biệt thêm lỗi nằm trong file gốc hay phép trích theo glyph; không gọi đây là OCR.

Giữ nguyên PDF/raw/pages/structured gốc. Sau khi kiểm chứng tái dựng raw, áp ledger [editorial-corrections.json](../../output/bible/editorial-corrections.json) vào runtime. Mỗi sửa có mã ổn định theo vị trí, sách/chương/câu, trang/dòng/cột, expectedLine, trước/sau, số lần kỳ vọng, nguồn/lý do và vai trò review. Khi anchor thay đổi phải dừng. Chỉ bỏ khoảng trắng, không đổi chữ/số/dấu câu.

PO xác nhận cách sửa ví dụ; coding agent rà soát20 mẫu âm tiết rõ như `c ủa`, `s ẽ`, `đ ến`, `nh ững`, ghi vai trò khác nhau, không nhận mọi sửa là PO đã hiệu đính. Có555 sửa ở447 đơn vị. Không ghép tự do tất cả từ hoặc áp từ điển khác vào chính văn.

Source map giữ originalText ở các đơn vị đã đổi và danh sách editorialCorrections để tái dựng cả bản raw và text hiển thị. Edition/reference v1 giữ nguyên vì không đổi sách/chương/nhãn câu; contentRevision đổi và manifest pin hash ledger/asset. Dấu trang/vị trí đọc cũ dùng lại được, không xóa dữ liệu cá nhân.

[Audit khoảng trắng](../../output/bible/android-full/bible_content.spacing-audit.json) quét toàn bộ2422trang:1.834 vị trí ứng viên/539chuỗi khác nhau/680trang. Sau đối chiếu ledger còn1.291 ứng viên cần review; ứng viên không đồng nghĩa lỗi chắc chắn. Các trường hợp ghép sai như `h em` nằm trong `an h em` cho thấy không thể tự xóa khoảng trắng bằng regex chung. Đây không phải chứng nhận555 sửa đã xử lý mọi lỗi corpus.

Quy tắc debug/public-release của ADR-004 giữ nguyên. Kết quả test/build/hash cập nhật tại [báo cáo Android](../06-quality/android-foundation.md).
