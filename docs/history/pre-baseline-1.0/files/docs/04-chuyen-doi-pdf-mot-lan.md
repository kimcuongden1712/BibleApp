# Chuyển đổi PDF Kinh Thánh một lần thành dữ liệu đọc offline

Phiên bản 0.3 | 24/10/2026 | Trạng thái: đã trích xuất toàn bộ và tạo cấu trúc bản thảo; chưa nghiệm thu chính văn/câu

## 1. Mục tiêu và phạm vi đã xác nhận

Người dùng có một PDF dự kiến dùng làm nguồn nội dung cho ứng dụng đọc Kinh Thánh tiếng Việt. Cần chuyển PDF thành văn bản một lần trong quá trình chuẩn bị dữ liệu để đưa vào bản mobile đơn giản, đọc offline và sớm thử với người dùng.

Đây là công việc nội bộ của dự án. Chức năng cho từng người dùng tải lên hoặc nhập PDF không thuộc MVP. Tìm kiếm bằng giọng nói, phát câu bằng âm thanh và theo dõi thói quen là hướng tương lai; bước chuyển đổi này chỉ chuẩn bị chính văn và tham chiếu có cấu trúc.

**Đã mở được `D:\BB.pdf` bằng mật khẩu do người dùng cung cấp, trích xuất toàn bộ lớp chữ và tạo bản thảo sách–chương.** Đã có TXT UTF-8 đọc được, JSON theo trang, JSON cấu trúc và báo cáo QA. Ranh giới câu, tiêu đề/chú thích và chính văn toàn bộ chưa được hiệu đính để dùng làm dữ liệu phát hành.

## 2. Đầu vào cần có

Kết quả kiểm tra file ngày 24/10/2026:

| Thuộc tính | Kết quả thực tế |
|---|---|
| Đường dẫn | `D:\BB.pdf` |
| Kích thước | 53.763.833 byte |
| SHA-256 | `81c0c45531336d0693302433d520282a806c5cabffbfb2321619b3e04b5d52be` |
| Truy cập | File có mã hóa; đã mở thành công bằng mật khẩu người dùng cung cấp. Không lưu mật khẩu trong tài liệu, script hoặc log |
| Số trang | 2.422 trang PDF |
| Kích thước trang quan sát | 612 × 792 point |
| Mẫu đã trích xuất thử | Trang PDF 1–6, 10, 20, 50, 100, 1.212 và 2.422 có lớp chữ tiếng Việt trích xuất được; chưa dùng OCR |
| Trích xuất toàn bộ | 2.422/2.422 trang, 4.136.489 ký tự văn bản trích xuất; không có trang văn bản rỗng hoặc ký tự thay thế U+FFFD |
| Nội dung quan sát | Đầu nguồn có nhãn “SÁNG THẾ KÝ 1:”; cuối nguồn có nội dung Khải Huyền và có chữ Hàn |
| Cấu trúc nhận diện từ nguồn | 66 tên sách, 1.189 nhãn chương; số chương liên tục trong từng sách. Đây là kết quả quan sát, không phải số lượng áp sẵn |
| Nhãn chương khác định dạng | 20 nhãn không có dấu hai chấm: I TÊ-SA-LÔ-NI-CA 5 và KHẢI HUYỀN 4–22; được nhận diện và giữ theo nguồn |
| Câu chưa nghiệm thu | 31.069 vị trí số ứng viên; 40 chương có chuỗi số ứng viên cần kiểm tra. Các số này không phải tổng số câu đã xác minh |
| Chưa xác định | Tên bản dịch/ấn bản thống nhất, tính đúng của toàn bộ chính văn, ranh giới câu/tiêu đề/chú thích và cách sử dụng phần nhiều ngôn ngữ |
| Đầu vào cần bổ sung | Thông tin ấn bản, người duyệt hiệu đính và quyết định phạm vi giữ phần nhiều ngôn ngữ |

Lần kiểm tra đầu không mở được bằng mật khẩu trống; trở ngại đó đã được giải quyết sau khi người dùng cung cấp mật khẩu. Các mẫu hiện tại chứng minh có lớp chữ dùng được ở các trang đã xem, chưa xác nhận toàn bộ PDF có chất lượng tương đương. Không suy diễn bản dịch hoặc hệ phái từ tên sách quan sát được.

Đã render và xem trực quan 12 trang PDF: 1, 3, 20, 100, 500, 1.000, 1.198, 1.500, 1.919, 2.200, 2.391 và 2.422. Các trang mẫu có một cột, số câu có thể sát chữ, thơ nhiều dòng và nội dung qua trang. Phần chữ Hàn, dấu `●` và một số tiêu đề màu ở phần Khải Huyền có thật trên hình PDF; giữ nguyên, không coi là lỗi trích xuất. Không từ mẫu này kết luận mọi trang có cùng bố cục.

Kiểm tra máy đã tái dựng chính xác toàn bộ **66.440 dòng nguồn**, gồm 63.318 dòng không rỗng và 3.122 dòng trống, từ JSON cấu trúc và các vị trí nguồn. Tất cả dòng được giữ trong phần nội dung, nhãn chương, tiêu đề sách hoặc vùng chưa gán; không có dòng không rỗng chưa gán. Đây là bằng chứng parser bảo toàn đầu ra trích xuất, không thay thế việc so sánh văn bản trích xuất với PDF.

| Đầu vào | Cần xác nhận |
|---|---|
| File PDF nguồn | Đã có và mở được `D:\BB.pdf`; giữ nguyên bản gốc và không lưu mật khẩu trong bộ đầu ra |
| Thông tin ấn bản | Tên sách/bản dịch, ngôn ngữ, đơn vị phát hành, năm hoặc phiên bản theo chính PDF; mục thiếu ghi rõ chưa xác định |
| Phạm vi nội dung | Toàn bộ phần có trong PDF hay một phần đã chọn; danh mục sách và thứ tự theo nguồn |
| Người duyệt nội dung | Người do chủ sản phẩm chỉ định, có thể đối chiếu tiếng Việt và duyệt các sửa lỗi so với kết quả trích xuất |
| Quyền sử dụng | Xác nhận nguồn và phạm vi quyền phù hợp với việc trích xuất, đóng gói/phân phối trong ứng dụng và đọc offline; lưu bằng chứng hoặc thông tin chờ xác nhận |

Thông tin nguồn và quyền dùng được ghi trong manifest dữ liệu. Chỉ thêm quyền audio/TTS nếu hướng phát âm thanh được chọn sau này; không mặc định quyền của văn bản bao gồm quyền âm thanh.

## 3. Khảo sát PDF trước khi chọn cách xử lý

Kiểm tra trên nhiều trang; một trang có thể chứa cả chữ số hóa và ảnh quét. Khả năng bôi chọn chữ không đủ để xác nhận văn bản trích xuất là đúng.

| Loại nguồn | Kiểm tra | Hướng xử lý đề xuất |
|---|---|---|
| PDF có lớp chữ đúng | Sao chép/trích xuất có giữ dấu, ký tự, số câu và thứ tự đọc không | Ưu tiên trích xuất chữ; kiểm tra bố cục và cấu trúc |
| PDF ảnh quét | Chữ là ảnh, không có lớp chữ dùng được | OCR tiếng Việt, giữ liên kết vùng ảnh; hiệu đính đối chiếu PDF |
| PDF kết hợp | Một số trang/vùng có chữ, vùng khác là ảnh hoặc có lớp OCR ẩn | Phân loại theo trang/vùng; tránh lấy hai lần cùng nội dung |
| PDF có font/mã hóa lỗi | Chữ nhìn đúng nhưng sao chép ra ký tự sai, mất dấu hoặc thay chữ | Thử cách đọc mã ký tự khác; dùng OCR vùng cần thiết nếu không phục hồi được, đưa vào danh sách duyệt |

Các đặc điểm cần ghi trong phiếu khảo sát:

- Bố cục một/hai/nhiều cột, thứ tự đọc cột, chỗ đổi bố cục và câu chạy qua trang.
- Tên sách, tiêu đề đoạn, số chương, số câu dạng thường hoặc chỉ số trên; dấu câu và khoảng trắng có ý nghĩa.
- Header/footer, số trang, tiêu đề lặp và dấu chia cột; phân biệt với chính văn.
- Chú thích cuối trang/cuối sách, ký hiệu chú thích, tham chiếu chéo, lời giới thiệu, mục lục và phụ lục.
- Chữ nghiêng/đậm, dấu ngoặc, gạch nối do xuống dòng, từ cổ, dấu thanh và ký tự khó phân biệt.
- Trang xoay, mờ, mất mép, trang đôi, trang trắng; thiếu/lặp trang nếu quan sát được.
- Nhãn trang in trong sách và số thứ tự trang PDF. Lưu hai trường riêng vì chúng có thể khác nhau.

Danh mục sách, chương và câu phải rút từ chính ấn bản này. Không áp sẵn một số lượng sách/câu, một hệ phái hoặc một sơ đồ đánh số từ nguồn khác.

## 4. Quy trình và các điểm kiểm tra

### Bước 1 — Tiếp nhận và đóng dấu nguồn

Giữ file gốc, tính SHA-256, ghi tên file, số trang PDF và ngày tiếp nhận. Tạo mã nguồn và phiên bản dữ liệu. Nếu PDF được thay thế, ghi nhận thành nguồn/phiên bản mới thay vì ghi đè mất dấu vết.

Kết quả: phiếu nguồn, phân loại ban đầu và danh sách thông tin cần bổ sung.

### Bước 2 — Làm mẫu đại diện

Chọn **8–12 trang đại diện nếu PDF đủ dài**; nếu ngắn hơn thì dùng toàn bộ. Mẫu cần bao phủ các dạng có thật trong nguồn: đầu sách, giữa chương, câu qua trang, hai cột, chú thích, ký tự khó đọc, trang quét hoặc font lỗi. Nếu 12 trang chưa bao phủ hết các dạng quan trọng, bổ sung mẫu và ghi lý do.

Đối chiếu mẫu trực tiếp với PDF, ghi từng sai khác và quy tắc xử lý. Không lấy các trang đầu liên tiếp làm mẫu duy nhất nếu chúng chủ yếu là bìa hoặc mục lục.

Điểm kiểm tra: chủ sản phẩm/người duyệt thống nhất cách nhận diện sách–chương–câu, thứ tự đọc, tách chú thích, phép chuẩn hóa và cách xử lý phần chưa rõ trước khi chạy toàn bộ. Đây là cơ sở ước lượng công việc, chưa phải xác nhận toàn bộ PDF đạt chất lượng mẫu.

### Bước 3 — Trích xuất toàn bộ và giữ bản thô

Lưu văn bản trích xuất/OCR theo từng trang trước hiệu đính, kèm ranh giới trang rõ ràng. Ghi cách lấy nội dung của từng trang/vùng. Bản thô giữ nguyên lỗi đầu ra để có thể truy vết; không dùng trực tiếp làm nguồn phát hành.

Với OCR, điểm tin cậy chỉ hỗ trợ xếp thứ tự ưu tiên kiểm tra. Điểm cao không chứng minh một câu đúng; điểm thấp không tự động cho phép thay ký tự. Các trang dùng trích xuất chữ cũng phải được kiểm tra.

### Bước 4 — Làm sạch và dựng cấu trúc

Áp dụng các quy tắc đã được duyệt: loại header/footer nhận diện chắc chắn; ghép dòng và cột đúng thứ tự; gắn nội dung vào sách, chương và nhãn câu; tách chú thích/tiêu đề khỏi chính văn. Giữ liên kết về trang và vùng nguồn cho mỗi đoạn/câu.

Mọi trường hợp không chắc chắn được đưa vào danh sách ngoại lệ. Ví dụ: một nhãn câu bị lặp, số câu không đọc được, câu ghép nhiều số, số thứ tự gián đoạn hoặc một từ có dấu mờ. Không tự bổ sung từ/câu từ bản dịch khác và không tự đánh lại số để tạo chuỗi liên tục.

Không dùng AI để diễn đạt lại, sửa giáo nghĩa hoặc thay cách dùng từ. Không tự sửa OCR theo suy đoán. Có thể tạo đề xuất sửa để người duyệt đối chiếu, nhưng chỉ đưa sửa đổi đã được xác nhận vào bản sạch. Giữ các biến thể chính tả của ấn bản; không hiện đại hóa ngôn ngữ ngoài phạm vi đã duyệt.

### Bước 5 — Kiểm tra cấu trúc và hiệu đính nội dung

Kiểm tra toàn bộ cấu trúc: mọi trang được phân loại, mọi phần chính văn có đầu ra, thứ tự sách/chương/câu theo nguồn, tham chiếu không xung đột và chú thích có liên kết đúng. Những chỗ đánh số khác thường nhưng đúng PDF phải được giữ và ghi nhận.

Đối chiếu chính văn toàn bộ với PDF là mục tiêu nghiệm thu đề xuất cho gói phát hành. Người duyệt phải xử lý hết danh sách nghi vấn; mẫu kiểm tra và điểm OCR không thay thế công việc này. Với chỗ không đọc được từ nguồn, ghi nhận chưa giải quyết và yêu cầu nguồn rõ hơn hoặc quyết định của người chịu trách nhiệm nội dung; không tự điền chữ rồi báo hoàn tất.

Nhật ký hiệu đính ghi tham chiếu, trang/vùng PDF, văn bản trước/sau, lý do, người duyệt và thời điểm. Sau mỗi lần sửa, chạy lại kiểm tra cấu trúc và cập nhật checksum đầu ra.

### Bước 6 — Nghiệm thu và bàn giao

Người phụ trách nội dung duyệt phiên bản cụ thể theo checksum; BA đối chiếu tiêu chí bên dưới. Nhóm phát triển nhập gói dữ liệu đã duyệt và thử hiển thị những trường hợp đại diện trên màn hình đọc. Thay đổi bản dịch hoặc thay nguồn sau nghiệm thu tạo phiên bản mới và kiểm tra tác động đến tham chiếu đã lưu.

## 5. Bộ đầu ra cần bàn giao

Các đầu ra thực tế hiện có trong `output/bible/`:

| Tệp thực tế | Tình trạng |
|---|---|
| `bb.raw.txt` | TXT UTF-8 trích xuất toàn bộ, có marker trang PDF; chưa hiệu đính |
| `bb.pages.jsonl` | Mỗi dòng là một trang: số trang, kích thước, số ký tự và văn bản; nguồn đầu vào cho bước dựng cấu trúc |
| `bb.manifest.json` | Thông tin nguồn, công cụ trích xuất, checksum và thống kê theo trang; không lưu mật khẩu |
| `bb.raw-qa.json` | Kết quả kiểm tra toàn bộ raw và kiểm tra chéo 12 trang mẫu; checksum, UTF-8 và thứ tự trang hợp lệ |
| `bb.structured.json` | Bản thảo 66 sách/1.189 chương, giữ các block nguyên văn và vị trí nguồn; số câu nằm trong `verse_candidates`, chưa được nhận là ranh giới câu đúng |
| `bb.reading.txt` | TXT thuận tiện đọc theo chương và marker trang; giữ nguyên từ ngữ, khoảng trắng bất thường, ký hiệu và phần nhiều ngôn ngữ; có nhãn bản thảo |
| `bb.structure-report.json` | Thống kê, 20 biến thể nhãn chương, 40 chương cần soát chuỗi ứng viên, kiểm tra tái dựng dòng nguồn và checksum đầu ra cấu trúc |

Script nội bộ: `scripts/extract_pdf_text.py` để trích xuất nguồn và `scripts/structure_bible_text.py` để dựng cấu trúc từ JSONL. Bước cấu trúc chỉ dùng bản trích xuất, không cần mật khẩu và không sửa raw/manifest của bước đầu.

Ánh xạ hiện tại nằm ngay trong JSON: `source_heading`, `title_occurrences`, `blocks` và `verse_candidates` chứa số trang/dòng nguồn; cột của ứng viên là vị trí ký tự trên dòng trích xuất, không phải tọa độ ảnh PDF. Chưa có tệp `source-map.json` riêng hoặc tọa độ vùng ảnh.

Để đạt nghiệm thu nội dung phát hành, bộ dữ liệu cần đáp ứng các đầu ra sau. Tên tệp là đề xuất; các tệp bản thảo ở trên có thể được nâng phiên bản sau khi duyệt:

| Đầu ra | Nội dung tối thiểu |
|---|---|
| `raw-pages.txt` | UTF-8; kết quả trích xuất/OCR trước hiệu đính; marker trang PDF rõ ràng; nhận biết nội dung trống hoặc không trích xuất được |
| `bible-clean.txt` | UTF-8; chính văn đã duyệt theo sách–chương–câu, có nhãn tham chiếu; không trộn header/footer hoặc chú thích vào câu |
| `notes.txt` | Chú thích nếu nguồn có, tách chính văn, có mã và tham chiếu liên kết; tiêu đề/lời giới thiệu được phân loại riêng trong dữ liệu cấu trúc |
| `bible.json` | Bộ dữ liệu có cấu trúc cho ứng dụng: thông tin bản dịch, danh mục sách, chương, nhãn câu, chính văn; tiêu đề và chú thích tách trường |
| `source-map.json` | Ánh xạ mỗi đơn vị nội dung về số trang PDF, nhãn trang in nếu có và vùng nguồn khi cần; hỗ trợ câu nằm trên nhiều trang/vùng |
| `qa-report.md` và nhật ký hiệu đính | Phạm vi mẫu, quy tắc chuyển đổi, kết quả kiểm tra toàn bộ, danh sách sai khác và cách giải quyết, người duyệt, trạng thái còn mở |
| `manifest.json` | Mã nguồn, thông tin ấn bản/quyền dùng, SHA-256 PDF, phiên bản schema/quy tắc/công cụ, phương pháp theo trang, phiên bản dữ liệu, thời điểm tạo, checksum các đầu ra và tham chiếu biên bản duyệt |

`bible-clean.txt` phục vụ đọc/kiểm tra thủ công; `bible.json` phục vụ tích hợp. Hai tệp phải được tạo từ cùng bộ dữ liệu đã duyệt để tránh sai khác. Bản thảo hiện tại chưa được đổi nhãn thành bản sạch đã duyệt. Định dạng JSON phát hành được chốt với người triển khai sau khi xử lý mẫu, không gắn bộ dữ liệu vào một framework mobile.

Mỗi sách/chương/đơn vị câu cần mã ổn định trong phạm vi nguồn. Giữ riêng nhãn hiển thị gốc và mã nội bộ; không bắt buộc mọi nhãn câu là một số nguyên. Việc ánh xạ sang bản dịch khác nằm ngoài công việc này.

## 6. Tiêu chí nghiệm thu đề xuất

| Mã | Điều kiện kiểm chứng |
|---|---|
| PDF-AC-01 | SHA-256 của file dùng chuyển đổi trùng manifest; có thông tin nguồn, phạm vi nội dung và người duyệt. Thông tin chưa biết được đánh dấu rõ |
| PDF-AC-02 | Mẫu đại diện đáp ứng quy tắc 8–12 trang/toàn bộ PDF ngắn và bao phủ các dạng quan trọng đã phát hiện; có kết quả đối chiếu và quy tắc được duyệt |
| PDF-AC-03 | Mọi trang PDF được ghi nhận là có nội dung trích xuất, trống, ngoài phạm vi đã duyệt hoặc ngoại lệ cần xử lý; không có trang bị bỏ qua không rõ lý do |
| PDF-AC-04 | Các tệp TXT giải mã UTF-8 thành công; dấu tiếng Việt, ký tự và dấu câu được kiểm tra với nguồn. Không còn ký tự thay thế hoặc lỗi mã hóa chưa được giải quyết |
| PDF-AC-05 | Danh mục, thứ tự sách/chương và nhãn câu khớp PDF trong phạm vi đã chọn. Mọi trường hợp thiếu/lặp/ghép nhãn được xác minh theo nguồn; không dùng tổng số câu cố định làm bằng chứng đầy đủ |
| PDF-AC-06 | Kiểm tra toàn bộ phát hiện được tham chiếu xung đột, nội dung rỗng ngoài ngoại lệ được duyệt và liên kết chú thích hỏng; không còn lỗi chưa giải quyết ở gói phát hành |
| PDF-AC-07 | Với trang hai cột/câu qua trang/chú thích, đầu ra sạch giữ đúng thứ tự đọc, không lặp/mất phần nối và không lẫn chú thích hoặc header/footer vào chính văn |
| PDF-AC-08 | Mỗi câu/đơn vị chính văn truy vết được về ít nhất một trang nguồn; câu qua trang có đủ các trang/vùng liên quan. Người duyệt có thể mở đúng vị trí để kiểm tra |
| PDF-AC-09 | Người duyệt đã đối chiếu toàn bộ chính văn theo phạm vi nghiệm thu; mọi đề xuất sửa có kết quả xác nhận. Không còn chữ/câu suy đoán hoặc ngoại lệ nội dung chưa giải quyết trong gói được đánh dấu sẵn sàng |
| PDF-AC-10 | TXT sạch và JSON có cùng nội dung, thứ tự và tham chiếu; JSON đọc được theo schema đã chốt; checksum tất cả đầu ra khớp manifest |
| PDF-AC-11 | Gói bàn giao gồm bản thô theo trang, bản sạch, dữ liệu cấu trúc, ánh xạ nguồn, báo cáo QA và manifest; có người chịu trách nhiệm duyệt phiên bản cụ thể |
| PDF-AC-12 | Khi tích hợp, các đoạn đại diện đã duyệt hiển thị đúng trên màn hình đọc offline, bao gồm dấu tiếng Việt, số câu, tiêu đề và chú thích nếu ứng dụng hỗ trợ; dữ liệu không bị sửa nghĩa trong quá trình nhập |

Không cam kết một tỷ lệ chính xác hoặc ngày hoàn thành trước khi có file và đánh giá mẫu. Các kiểm tra cấu trúc/chỉ số OCR cung cấp bằng chứng hỗ trợ; xác nhận tính đúng của văn bản phải dựa trên đối chiếu nguồn và người duyệt nội dung.

## 7. Quyết định tiếp theo

1. Chỉ định người duyệt hiệu đính; xác nhận ấn bản, phạm vi sử dụng cho MVP offline và quyết định đối với phần nhiều ngôn ngữ.
2. Soát 40 chương có chuỗi ứng viên bất thường bằng trang/dòng ghi trong báo cáo; giữ nguyên dữ liệu khi chưa có căn cứ sửa. Chuỗi số liên tục của các chương còn lại cũng chưa chứng minh ranh giới câu đúng.
3. Chốt quy tắc phân biệt số câu, tiêu đề, lời giải thích và chú thích dựa trên bố cục nguồn. Dữ liệu hiện chưa tách chắc chắn các loại này, nên chưa gán toàn bộ nội dung giữa hai số vào một câu.
4. Hiệu đính theo phạm vi nghiệm thu, ghi nhật ký sửa và duyệt phiên bản cụ thể; sau đó mới sử dụng dữ liệu câu cho điều hướng, tìm kiếm bằng giọng nói hoặc phát âm thanh.
