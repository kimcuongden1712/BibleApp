# Kết quả chuyển PDF thành văn bản

Ngày thực hiện: 24/10/2026. Nguồn: `D:\BB.pdf`, giữ nguyên file gốc.

**Đã hoàn tất trích xuất lớp chữ của toàn bộ 2.422 trang.** Bản thô có 4.136.489 ký tự; không dùng OCR. Đầu ra văn bản đã có, nhưng chưa phải ấn bản được hiệu đính toàn bộ hoặc dữ liệu câu đã được duyệt để phát hành ứng dụng.

| Tệp | Công dụng và trạng thái |
|---|---|
| [bb.raw.txt](bb.raw.txt) | TXT UTF-8 đầy đủ theo trang, có marker trang và ngắt trang; giữ kết quả trích xuất trước hiệu đính |
| [bb.reading.txt](bb.reading.txt) | Bản đọc theo sách/chương đã nhận diện; còn là bản thảo, giữ nguyên nội dung và khoảng trắng từ nguồn |
| [bb.pages.jsonl](bb.pages.jsonl) | Mỗi dòng là một trang: số trang, kích thước, số ký tự và text; dùng để đối chiếu/truy vết |
| [bb.structured.json](bb.structured.json) | Bản nháp 66 sách / 1.189 chương, các khối nguyên văn và vị trí số câu ứng viên; chưa phải JSON câu sẵn sàng tích hợp |
| [bb.manifest.json](bb.manifest.json) | Nguồn, SHA-256, phiên bản công cụ, thống kê trang và checksum đầu ra thô; không chứa mật khẩu |
| [bb.raw-qa.json](bb.raw-qa.json) | Kiểm tra toàn vẹn trích xuất, trang rỗng, lỗi ký tự và mẫu đối chiếu độc lập |
| [bb.structure-report.json](bb.structure-report.json) | Thống kê cấu trúc, ngoại lệ, giới hạn parser và checksum đầu ra cấu trúc |
| [bb.delivery-check.json](bb.delivery-check.json) | Kiểm tra bàn giao: tái dựng dòng nguồn, checksum và liên kết tài liệu |

## Mức đã kiểm chứng

- Có đủ 2.422 mã trang liên tục, không trang rỗng, không ký tự thay thế U+FFFD, noncharacter hoặc control bất thường trong bản thô. Checksum đầu ra khớp và SHA-256 nguồn không thay đổi.
- Đã render/xem trực quan 12 trang: 1, 3, 20, 100, 500, 1.000, 1.198, 1.500, 1.919, 2.200, 2.391, 2.422. Các mẫu có văn xuôi, thơ, chuyển chương trong trang và phần nhiều ngôn ngữ.
- Đối chiếu lớp chữ bằng PDFium độc lập trên 12 trang: 8 trang trùng khi bỏ khoảng trắng; 4 trang có tổng cộng 10 khác biệt do PDFium trả U+FFFE ở dấu gạch nối cuối dòng, trong khi pypdf trả dấu `-` nhìn thấy trên PDF. Giữ bản pypdf, không tự sửa văn bản.
- Nhận diện 66 tên sách và 1.189 nhãn chương từ chính nguồn, không dùng tổng số bên ngoài để điền thiếu. Đây là quan sát cấu trúc, không xác nhận bản dịch hoặc hệ phái.
- Có 31.069 vị trí số ứng viên; đây **không phải số câu đã được xác minh**. Có 40 chương cần rà soát chuỗi số ứng viên; các chương không bị cảnh báo cũng chưa được xác nhận ranh giới câu.
- Tái dựng chính xác toàn bộ 66.440 dòng nguồn, gồm cả dòng trống, từ dữ liệu cấu trúc; không thất lạc dòng khi tách sách/chương.
- Có chữ Hàn thật ở 11 trang cuối theo báo cáo. Giữ nguyên; không suy diễn đây là lỗi OCR hoặc tự loại bỏ.

## Phần cần hoàn thiện trước khi dùng làm chính văn phát hành

1. Xác nhận tên/phiên bản ấn bản, nguồn và phạm vi quyền phân phối offline.
2. Duyệt quy tắc tách câu, tiêu đề, chú thích và các trường hợp đánh số khác thường; xử lý ngoại lệ từ báo cáo cấu trúc.
3. Hiệu đính khoảng trắng, dấu nối khi xuống dòng và phần chưa rõ bằng cách đối chiếu PDF; không thay từ hoặc diễn đạt lại theo suy đoán.
4. Người phụ trách nội dung duyệt một phiên bản cụ thể, rồi mới tạo dữ liệu câu ổn định cho ứng dụng. Không dùng `verse_candidates` như một API câu đã được xác minh.

## Công cụ tái lập

Các script là công cụ nội bộ chạy một lần cho nguồn này, không phải tính năng nhập PDF trong ứng dụng:

- [Trích xuất PDF](../../scripts/extract_pdf_text.py): cần Python và `pypdf`; nhập mật khẩu khi được hỏi hoặc cấp qua biến môi trường cho tiến trình, không lưu vào script/tệp đầu ra.
- [Dựng bản nháp cấu trúc](../../scripts/structure_bible_text.py): đọc JSONL đã có; không cần PDF hoặc mật khẩu; quy tắc được thiết kế theo bố cục quan sát của nguồn này.

Thông tin yêu cầu nghiệp vụ và nghiệm thu chi tiết: [quy trình chuyển đổi một lần](../../docs/04-chuyen-doi-pdf-mot-lan.md).
