# ADR-007 — Tách tiêu đề theo bằng chứng font PDF

Ngày26/10/2026. Status: Implemented in pending source; Android build/device NOT_RUN. Nguồn sản phẩm D-20/CHG-007; lựa chọn kỹ thuật của coding agent, không phải PO duyệt toàn chính văn.

## Bối cảnh và quyết định

Text extraction cũ làm mất font nên tiêu đề giữa chương bị nhập vào text của câu trước. Không dùng danh sách từ khóa hoặc regex theo ý nghĩa tiếng Việt để xóa văn bản. Đọc font runs từ PDF nguồn bất biến và chỉ dùng khi visitor tái tạo chính xác raw text/hash từng trang. Dòng đậm ngoài marker câu chuyển thành section; prefix được giữ, range nghiêng kề tiêu đề ghép vào cùng mục.

Runtime tách `BibleSection` khỏi chính văn, chứa beforeVerse hoặc withinVerse/at_offset/offsetUTF-16. Loader/model xác nhận anchor và giới hạn offset. Reader hiện section đậm ở vị trí nguồn; search, bookmark và footer dùng text của câu không trộn tiêu đề. Các offset không phụ thuộc dấu chấm hoặc bản dịch khác.

## Hệ quả và giới hạn

Source-map giữ originalText, source spans, headingRemovals và editorialCorrections; không ghi đè raw/PDF hoặc đổi nhãn câu ghép/vắng. Typography là evidence trích máy, không là hiệu đính thần học/quyền phân phối. Inline notes chưa có bằng chứng font giữ nguyên. Khi PDF/hash/font thay đổi phải dừng và tái kiểm chứng, không đoán kết quả. Extractor cần pypdf; packager dùng JSON evidence và Python stdlib, không cần mật khẩu PDF ở runtime.

28Python cases kiểm toàn corpus/source reconstruction và54JVM cases kiểm core/model trong run này; chưa xác nhận renderer Android/launcher trên thiết bị. Bằng chứng và hash ở [pending source](../06-quality/pending-source-changes.md).
