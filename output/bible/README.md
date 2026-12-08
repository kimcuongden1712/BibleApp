# Kết quả chuyển PDF thành văn bản

Asset guide của baseline **NL-REQ-1.0**. Quy trình, schema và PDF-AC hiện hành được định nghĩa tại [chuẩn bị nội dung](../../docs/04-architecture/content-preparation.md). Các thống kê dưới đây mô tả artifacts đã có, không thay cho phê duyệt nội dung hoặc giấy phép.

Trích xuất gốc: 24/10/2026; tích hợp corpus Android full: 26/10/2026. Nguồn: `D:\BB.pdf`, giữ nguyên file gốc.

**Đã hoàn tất trích xuất lớp chữ của toàn bộ 2.422 trang.** Bản thô có 4.136.489 ký tự; không dùng OCR. Đầu ra văn bản đã có, nhưng chưa phải ấn bản được hiệu đính toàn bộ hoặc dữ liệu câu đã được duyệt để phát hành ứng dụng.

Android hiện dùng corpus phát triển đầy đủ **66 sách/1.189 chương**, thay 4 chương mẫu. Có **31.082 đơn vị text**, bao phủ 31.086 nhãn số, giữ 4 nhãn gộp và 15 khoảng trống nguồn; trạng thái `full_corpus_unreviewed`. Đây là số quan sát khi đóng gói, không phải chứng nhận số câu chuẩn hoặc quyền phát hành. Source app cấu hình bản `0.2.0-full`; kết quả build/test và APK đúng phiên bản xem [báo cáo phase](../../docs/06-quality/android-foundation.md).

| Tệp | Công dụng và trạng thái |
|---|---|
| [bb.raw.txt](bb.raw.txt) | TXT UTF-8 đầy đủ theo trang, có marker trang và ngắt trang; giữ kết quả trích xuất trước hiệu đính |
| [bb.reading.txt](bb.reading.txt) | Bản đọc theo sách/chương đã nhận diện; còn là bản thảo, giữ nguyên nội dung và khoảng trắng từ nguồn |
| [bb.pages.jsonl](bb.pages.jsonl) | Mỗi dòng là một trang: số trang, kích thước, số ký tự và text; dùng để đối chiếu/truy vết |
| [bb.structured.json](bb.structured.json) | Bản nháp 66 sách / 1.189 chương, các khối nguyên văn và vị trí số câu ứng viên; đầu vào bất biến cho packager full, không sửa thành gói phát hành |
| [bb.manifest.json](bb.manifest.json) | Nguồn, SHA-256, phiên bản công cụ, thống kê trang và checksum đầu ra thô; không chứa mật khẩu |
| [bb.raw-qa.json](bb.raw-qa.json) | Kiểm tra toàn vẹn trích xuất, trang rỗng, lỗi ký tự và mẫu đối chiếu độc lập |
| [bb.structure-report.json](bb.structure-report.json) | Thống kê cấu trúc, ngoại lệ, giới hạn parser và checksum đầu ra cấu trúc |
| [bb.delivery-check.json](bb.delivery-check.json) | Kiểm tra bàn giao: tái dựng dòng nguồn, checksum và liên kết tài liệu |
| [android-full/bible_content.json](android-full/bible_content.json) | Corpus runtime full phát triển: 1.189 chương, text/xuống dòng nguyên trạng, khoảng nhãn, prefix sections; 7.710.386 byte |
| [android-full/bible_content.manifest.json](android-full/bible_content.manifest.json) | Checksum/edition/counts/giới hạn và `release_ready:false`; edition `bb-full-81c0c4553133-v1` |
| [android-full/bible_content.qa.json](android-full/bible_content.qa.json) | Kiểm tra source accounting, hai spacing markers, bảy false candidates, bốn range units và 15 khoảng trống có nguồn |
| [android-full/source-map.json](android-full/source-map.json) | Vị trí dòng/cột, marker gốc, prefix và hash thân chương; giữ ngoài APK, có thể dựng lại toàn bộ thân chương |

## Mức đã kiểm chứng

- Có đủ 2.422 mã trang liên tục, không trang rỗng, không ký tự thay thế U+FFFD, noncharacter hoặc control bất thường trong bản thô. Checksum đầu ra khớp và SHA-256 nguồn không thay đổi.
- Đã render/xem trực quan 12 trang: 1, 3, 20, 100, 500, 1.000, 1.198, 1.500, 1.919, 2.200, 2.391, 2.422. Các mẫu có văn xuôi, thơ, chuyển chương trong trang và phần nhiều ngôn ngữ.
- Đối chiếu lớp chữ bằng PDFium độc lập trên 12 trang: 8 trang trùng khi bỏ khoảng trắng; 4 trang có tổng cộng 10 khác biệt do PDFium trả U+FFFE ở dấu gạch nối cuối dòng, trong khi pypdf trả dấu `-` nhìn thấy trên PDF. Giữ bản pypdf, không tự sửa văn bản.
- Nhận diện 66 tên sách và 1.189 nhãn chương từ chính nguồn, không dùng tổng số bên ngoài để điền thiếu. Đây là quan sát cấu trúc, không xác nhận bản dịch hoặc hệ phái.
- Parser lịch sử `0.1.1` ghi 31.069 vị trí số ứng viên và 40 chương cảnh báo. Báo cáo đó được giữ nguyên. Packager full mới xử lý nhận diện marker có nguồn và giữ gap/range; không tuyên bố đã hiệu đính 40 chương hoặc toàn corpus.
- Tái dựng chính xác toàn bộ 66.440 dòng nguồn, gồm cả dòng trống, từ dữ liệu cấu trúc; không thất lạc dòng khi tách sách/chương.
- Có chữ Hàn thật ở 11 trang cuối theo báo cáo. Giữ nguyên; không suy diễn đây là lỗi OCR hoặc tự loại bỏ.
- Packager full dựng lại đúng 66.440 dòng nguồn và mọi thân chương, truy vết từng substring về dòng/cột. Text, xuống dòng, chữ Hàn và số không phải marker được giữ nguyên. Heading/chú thích/cross-reference giữa chương còn trong text, được gắn `notes_status`; chưa chứng nhận các đơn vị máy tách là chính văn sạch.

## Phần cần hoàn thiện trước khi dùng làm chính văn phát hành

1. Xác nhận tên/phiên bản ấn bản, nguồn và phạm vi quyền phân phối offline.
2. Duyệt quy tắc tách câu, tiêu đề, chú thích và các trường hợp đánh số khác thường; xem ngoại lệ từ báo cáo cũ và QA full. Không điền text cho 15 nhãn vắng mặt, không tự chia text của bốn nhãn gộp.
3. Hiệu đính khoảng trắng, dấu nối khi xuống dòng và phần chưa rõ bằng cách đối chiếu PDF; không thay từ hoặc diễn đạt lại theo suy đoán.
4. Người phụ trách nội dung duyệt một phiên bản cụ thể, rồi mới tạo dữ liệu câu ổn định cho ứng dụng. Không dùng `verse_candidates` như một API câu đã được xác minh.

## Công cụ tái lập

Các script là công cụ nội bộ chạy một lần cho nguồn này, không phải tính năng nhập PDF trong ứng dụng:

- [Trích xuất PDF](../../scripts/extract_pdf_text.py): cần Python và `pypdf`; nhập mật khẩu khi được hỏi hoặc cấp qua biến môi trường cho tiến trình, không lưu vào script/tệp đầu ra.
- [Dựng bản nháp cấu trúc](../../scripts/structure_bible_text.py): đọc JSONL đã có; không cần PDF hoặc mật khẩu; quy tắc được thiết kế theo bố cục quan sát của nguồn này.
- [Đóng gói corpus full phát triển](../../scripts/android/prepare_full_content.py): đọc pages/structured/catalog có checksum; tạo `android-full` và source map/QA; tùy chọn `--output-dir app/src/debug/assets` chỉ ghi asset/manifest runtime. Không cần PDF/mật khẩu; từ chối main/release output. Chi tiết lệnh/quy tắc và nghiệm thu ở tài liệu chuẩn bên dưới.

Thông tin yêu cầu nghiệp vụ và nghiệm thu chi tiết: [quy trình nội dung hiện hành](../../docs/04-architecture/content-preparation.md). Bản guide trước hợp nhất được giữ nguyên trong [snapshot lịch sử](../../docs/history/pre-baseline-1.0/files/output/bible/README.md).
