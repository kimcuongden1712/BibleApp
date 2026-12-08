# Chuẩn bị và nghiệm thu nội dung Kinh Thánh

Thuộc baseline **NL-REQ-1.1**, ngày 25/10/2026; cập nhật tích hợp corpus phát triển **26/10/2026**. Tài liệu chuẩn cho quy trình nội dung nội bộ và các ID `PDF-AC-01` đến `PDF-AC-12` được giữ nguyên từ bản gốc. Phạm vi chức năng của người đọc xem [sản phẩm](../01-product/product-specification.md); ranh giới công cụ xem [kỹ thuật](technical-specification.md).

Chuyển PDF sang text được thực hiện một lần để chuẩn bị nội dung. MVP không có chức năng cho người dùng nhập hoặc tải PDF lên ứng dụng. Android hiện tích hợp toàn bộ corpus trích xuất theo [ADR-004](../decisions/ADR-004-full-pdf-content.md), thay dữ liệu mẫu 4 chương. Đây vẫn là bản phát triển chưa hiệu đính toàn bộ, chưa nghiệm thu chính văn phát hành.

## 1. Nguồn và kết quả đã có

| Thuộc tính | Hiện trạng có bằng chứng |
|---|---|
| Nguồn cục bộ | `D:\BB.pdf`, ngoài repository; 53.763.833 byte, có mã hóa |
| SHA-256 PDF | `81c0c45531336d0693302433d520282a806c5cabffbfb2321619b3e04b5d52be` |
| Phương pháp | Lớp text bằng pypdf; manifest lần trích ghi pypdf `6.10.0`, không OCR |
| Phạm vi raw | 2.422 trang PDF liên tục, 4.136.489 ký tự; các `char_count` khớp text |
| Cấu trúc quan sát | 66 sách, 1.189 nhãn chương; parser `0.1.1`, schema draft `0.1` |
| Số ứng viên lịch sử | Parser `0.1.1` ghi 31.069 vị trí số; không phải tổng số câu đã xác minh. Báo cáo cũ giữ `verified_verses: 0` |
| Ngoại lệ lịch sử | 20 nhãn chương không có dấu hai chấm; 40 chương bị cảnh báo chuỗi ứng viên trong parser cũ. Packager mới xử lý nhận diện cơ học theo anchor, không sửa báo cáo cũ hoặc tuyên bố đã hiệu đính |
| Bảo toàn dòng | Báo cáo ghi tái dựng đúng 66.440 dòng: 63.318 không rỗng và 3.122 trống, không dòng không rỗng chưa gán |
| Review trước đó | Báo cáo ghi render/xem 12 trang và đối chiếu độc lập PDFium 12 trang; chưa phải hiệu đính toàn bộ |
| Nhiều ngôn ngữ | Báo cáo ghi chữ Hàn ở 11 trang cuối; không tự loại bỏ hoặc coi là lỗi OCR |
| Fixture UI | 4 chương, 113 câu mẫu; giữ metadata nguồn/trang và nhãn chưa hiệu đính |
| Corpus Android hiện hành | 66 sách/1.189 chương, 31.082 đơn vị text bao phủ 31.086 nhãn số; 4 nhãn gộp, 15 nhãn vắng trong thân nguồn. `full_corpus_unreviewed`, edition `bb-full-81c0c4553133-v1` |

[Quan sát audit](../audits/2026-10-25/observations.json) đã đọc/parse toàn bộ JSON/JSONL, kiểm tra counts và đối chiếu hash hiện tại của PDF, raw, pages, structured, reading và parser với manifest/báo cáo. Audit không mở lại PDF bằng mật khẩu, không render lại các trang hoặc chứng nhận quyền sử dụng. Review mẫu đã ghi ở báo cáo cũ được xem là bằng chứng lịch sử, không phải một đợt hiệu đính mới.

### Đầu ra thực tế và quyền sở hữu dữ liệu

| Tệp | Vai trò và trạng thái |
|---|---|
| [bb.raw.txt](../../output/bible/bb.raw.txt) | Raw UTF-8 với marker trang, giữ đầu ra trước sửa; bất biến làm chứng cứ khi hiệu đính |
| [bb.pages.jsonl](../../output/bible/bb.pages.jsonl) | Bản trích theo trang, đầu vào chính cho parser/source map |
| [bb.manifest.json](../../output/bible/bb.manifest.json) | Metadata PDF/công cụ, số trang/ký tự, SHA-256 raw/pages; trạng thái `extracted_text_unreviewed` |
| [bb.structured.json](../../output/bible/bb.structured.json) | Books/chapters/blocks/candidate markers; `draft_not_release_ready` |
| [bb.reading.txt](../../output/bible/bb.reading.txt) | Bản đọc có marker sách/chương/trang; giữ nguyên văn và khoảng trắng bất thường |
| [bb.structure-report.json](../../output/bible/bb.structure-report.json) | Kiểm tra parser, ngoại lệ, checksum; `release_ready: false` |
| [bb.raw-qa.json](../../output/bible/bb.raw-qa.json) | Kết quả QA raw và đối chiếu mẫu đã ghi trước đây; chưa có script producer đầy đủ trong repository |
| [bb.delivery-check.json](../../output/bible/bb.delivery-check.json) | Kết quả bàn giao đã ghi trước đây; một số lệnh tạo/kiểm tra chưa được lưu thành công cụ tái lập |
| [android-full/bible_content.json](../../output/bible/android-full/bible_content.json) | Asset full phát triển nhỏ gọn, giữ text/xuống dòng; 7.710.386 byte. Bản runtime được chép vào debug assets, không phải gói release |
| [android-full/bible_content.manifest.json](../../output/bible/android-full/bible_content.manifest.json) | Checksum asset/nguồn, edition, counts, `release_ready:false` và giới hạn |
| [android-full/bible_content.qa.json](../../output/bible/android-full/bible_content.qa.json) | Accounting, quy tắc ngoại lệ theo vị trí nguồn, 4 nhãn gộp, 15 khoảng trống và giới hạn; không phải biên bản duyệt chính văn |
| [android-full/source-map.json](../../output/bible/android-full/source-map.json) | Dòng/cột text, marker nguyên trạng, prefix và hash thân chương; giữ ngoài APK để tránh nhân đôi corpus trong bộ nhớ |

Các file dữ liệu và báo cáo là chứng cứ/đầu ra; nội dung hướng dẫn ở README output chỉ nên dẫn về tài liệu này sau hợp nhất. Không duy trì thêm một quy trình chuẩn độc lập tại mỗi output.

## 2. Mô hình thảo và provenance

| Cấp | Các trường thực tế | Hợp đồng truy vết |
|---|---|---|
| JSONL page | `page`, `width`, `height`, `char_count`, `text` | ID trang PDF liên tục; text nguyên trạng đầu ra trích |
| Structured root | `schema_version`, `parser_version`, `status`, `source`, `limitations`, `unassigned_blocks`, `books` | Gắn checksum đầu vào và giới hạn phương pháp |
| Book | `id`, `name`, `title_occurrences`, `chapters` | Tên/thứ tự quan sát từ nguồn; vị trí tiêu đề được giữ |
| Chapter | `id`, `number`, `source_heading`, `source_pages`, `blocks`, `verse_candidates`, các trạng thái | Nhãn chương và phần thân có thể tái dựng về dòng nguồn |
| Block | `page`, `line_start`, `line_end`, `text` | Bảo toàn chữ và dòng; chưa tách chắc chắn chú thích/tiêu đề/đoạn |
| Candidate | `label`, `page`, `line`, `column_start`, `column_after_marker`, `marker_style` | Vị trí số ứng viên trong text trích, không phải ranh giới câu được duyệt hoặc tọa độ ảnh |

Source map phát triển hiện có tại `android-full/source-map.json`; chưa có tọa độ vùng ảnh hoặc schema câu phát hành được duyệt. Mã `source-book-NNN` giữ thứ tự nguồn; edition phát triển riêng theo PDF hash và schema giúp không nhập nhằng với fixture cũ. Danh tính ấn bản phát hành/chính sách tương thích vẫn cần chốt. Không bổ sung câu thiếu từ bản dịch khác để đạt một tổng số được coi là chuẩn.

### 2.1 Corpus full phát triển và ngoại lệ có nguồn

[Packager](../../scripts/android/prepare_full_content.py) đọc structured/pages có checksum và catalog tên sách đã giữ, không mở lại PDF hay cần mật khẩu. Mỗi đơn vị runtime có `number`, `endNumber`, `text` nguyên trạng, `sourcePages`; prefix trước marker đầu thành section. D-20 bổ sung phân tách theo font của toàn PDF (xem mục cuối): heading/prefix thành sections; inline notes/cross-reference không có bằng chứng font vẫn giữ nguyên. Runtime text có spacing overlay và tách metadata; raw/source-map bất biến là nơi tái dựng nguồn, không coi runtime là raw.

Các xử lý nhận diện cụ thể được ghi đầy đủ trong QA:

- Nhận thêm 20 marker có dấu ngoặc mở ngay sau số; dấu ngoặc vẫn thuộc nguyên văn.
- Hai marker bị tách chữ số ở Phi-líp 3:18 và I Ti-mô-thê 5:14 được giải danh tính theo dòng nguồn chính xác; không thay chuỗi gốc.
- Bảy số là kích thước, khối lượng, cross-reference hoặc số trong heading bị loại khỏi danh sách marker; text chứa chúng được giữ.
- Bốn nhãn gộp Phục Truyền 13:17–18, Quan Xét 20:27–28, Gióp 39:1–2, Thi Thiên 105:5–6 giữ một text chung và khoảng nhãn, không tự chia/nhân bản câu.
- Mười lăm nhãn không thấy trong thân nguồn được ghi khoảng trống: Ma-thi-ơ 17:21/18:11/23:14; Mác 7:16/9:44/9:46/11:26/15:28; Lu-ca 17:36/23:17; Giăng 5:4; Công Vụ 8:37/15:34/24:7/28:29. Không suy diễn lý do và không nhập text thay thế.

QA dựng lại đúng 66.440 dòng nguồn và nguyên văn từng thân chương bằng prefix + marker gốc + text. Đây là bảo toàn dữ liệu cơ học; các con số 31.082/31.086 là quan sát đầu ra, không phải số câu chuẩn bên ngoài hay chứng nhận đã hiệu đính. Evidence kiểm thử tích hợp theo build nằm tại [báo cáo phase](../06-quality/android-foundation.md).

## 3. Quy tắc xử lý và trách nhiệm duyệt

1. Giữ PDF/raw theo checksum. Thay nguồn tạo revision nguồn mới và đánh giá tác động, không làm mất bản trước.
2. Chọn mẫu đại diện 8–12 trang nếu đủ dài, hoặc toàn bộ nguồn ngắn; bổ sung nếu còn bố cục chưa được bao phủ. Mẫu cần có văn xuôi, thơ, câu qua trang, tiêu đề/chú thích, glyph và phần nhiều ngôn ngữ thực sự quan sát.
3. Ghi quy tắc ghép dòng, phân biệt tiêu đề/số câu/chú thích/header/footer và phép chuẩn hóa. Người duyệt xác nhận quy tắc trước khi đưa vào bản sạch.
4. Trích/bảo toàn mọi trang, phân loại trang trống hoặc ngoại lệ có căn cứ. Giữ bản thô để đối chiếu; không lấy OCR confidence làm bằng chứng câu đúng.
5. Dựng cấu trúc với nguồn trang/dòng/vùng khi cần. Mỗi trường hợp mơ hồ vào danh sách ngoại lệ; không tự đánh lại số, thay từ, diễn đạt lại hoặc sửa giáo nghĩa.
6. Đối chiếu chính văn theo phạm vi nghiệm thu. 40 chương cảnh báo của parser cũ và ngoại lệ có nguồn trong QA full là ưu tiên rà soát; xử lý marker cơ học chưa thay hiệu đính. Chương không cảnh báo vẫn cần kiểm chứng ranh giới/nội dung. Giữ chữ Hàn, dấu `●`, dấu cộng, gạch nối và khoảng trắng khi chưa có quyết định dựa trên nguồn.
7. Nhật ký sửa ghi tham chiếu, trang/vùng nguồn, trước/sau, lý do, người duyệt và thời điểm. Chạy lại kiểm tra cấu trúc/checksum sau sửa và duyệt một phiên bản cụ thể.
8. Tạo gói phát hành từ dữ liệu đã duyệt rồi kiểm tra nhập/hiển thị trên Android. Cập nhật nguồn/nhãn câu phải có đánh giá tương thích dấu trang và câu neo.

Chủ sản phẩm chỉ định đầu mối nội dung; người duyệt phải có khả năng đối chiếu tài liệu nguồn. Trường hợp không đọc được cần nguồn rõ hơn hoặc quyết định của người có trách nhiệm, không được tự điền chữ rồi báo hoàn tất.

## 4. Hợp đồng dữ liệu phát hành cần hoàn thiện

Gói phát triển đã chọn JSON nhỏ gọn và manifest/source map riêng theo ADR-004. Định dạng và biên bản gói **phát hành được duyệt** còn phải hoàn thiện; không đồng nhất `bible_content.json` hiện có với chính văn sạch. Các vai trò dưới đây là yêu cầu đầu ra phát hành:

| Vai trò | Nội dung bắt buộc |
|---|---|
| Raw theo trang | Text trước hiệu đính, phương pháp trích/OCR theo trang/vùng và trường hợp ngoài phạm vi |
| Chính văn sạch | Văn bản đã duyệt theo đơn vị sách/chương/câu, nhãn nguồn; phân biệt tiêu đề/chú thích |
| Dữ liệu tích hợp | Schema được chốt, edition/source identity, mã ổn định, thứ tự, nhãn hiển thị, chính văn và cấu trúc liên quan |
| Source map | Mỗi đơn vị về trang PDF, nhãn trang in nếu có và vùng khi cần; câu qua trang liên kết đầy đủ |
| Manifest | Mã nguồn, ấn bản/ngôn ngữ/chủ thể quyền/điều kiện dùng, SHA-256 nguồn, schema/rules/tool versions, data version, app compatibility, checksums và biên bản duyệt |
| QA và nhật ký hiệu đính | Quy tắc, phạm vi, kết quả kiểm tra, ngoại lệ và cách xử lý, người duyệt phiên bản cụ thể |

TXT sạch và dữ liệu tích hợp phải sinh từ cùng bộ nội dung chuẩn, không được sửa riêng từng bản. Danh tính ấn bản, version gói và mã tham chiếu cần hỗ trợ phát hiện tương thích/migration; không dùng nguồn không rõ để nâng cấp một gói đã duyệt.

## 5. Tiêu chí nghiệm thu nội dung được giữ nguyên ID

Các điều kiện dưới đây được chuyển nguyên văn từ tài liệu nguồn trước hợp nhất. Chúng là hợp đồng cần kiểm chứng, không phải danh sách đã đạt. Trạng thái bằng chứng tổng thể: **chưa nghiệm thu nội dung phát hành**; chi tiết kiểm tra quản lý tại [kiểm chứng](../06-quality/verification.md).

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

Hash/cấu trúc đúng chỉ hỗ trợ một phần các điều kiện. Không đánh dấu toàn bộ PDF-AC đã đạt vì đếm đủ trang hoặc ứng viên.

## 6. Lệnh tái lập có thật

Các lệnh này dùng CLI hiện có và **chưa được chạy lại trong đợt hợp nhất**. Tạo thư mục đầu ra khác để so sánh, không ghi đè nguồn/báo cáo đã bàn giao:

```text
python scripts/extract_pdf_text.py "D:\BB.pdf" --output output/bible/rebuild-review
python scripts/structure_bible_text.py --input output/bible/rebuild-review/bb.pages.jsonl --output output/bible/rebuild-review
```

Lệnh trích yêu cầu Python/pypdf, đọc mật khẩu bằng prompt nếu cần; không lưu giá trị. Lệnh cấu trúc chỉ đọc JSONL nên không cần PDF/mật khẩu. Khi không cần tái trích, dùng các đầu ra raw có checksum đã biết và chỉ chuẩn bị bản làm việc mới cho hiệu đính. Không tự tạo kết quả “pass” cho `bb.raw-qa.json`/`bb.delivery-check.json` khi quy trình tái lập của chúng chưa được ghi đủ.

Packager full đã được chạy với dữ liệu hiện có; Python stdlib, không cần PDF/mật khẩu, không sửa raw/structured/report cũ:

```text
python scripts/android/prepare_full_content.py
python -m unittest discover -s scripts/android -p test_prepare_full_content.py -v
python scripts/android/prepare_full_content.py --output-dir app/src/debug/assets
```

Lệnh đầu tạo output `android-full`/QA/source map; lệnh cuối chỉ chép hai file runtime asset/manifest vào debug. Không ghi vào `src/main`/`src/release`; production release guard vẫn chặn. Khi nguồn/checksum/anchor thay đổi phải điều tra ngoại lệ và ghi revision, không sửa parser để lấp nhãn.

## 7. Các blocker trước đóng gói/phân phối

- Danh tính ấn bản/bản dịch, nguồn phát hành, phạm vi nhiều ngôn ngữ và người duyệt chưa xác minh đủ.
- Chưa có bằng chứng quyền phù hợp cho đóng gói text, phân phối/offline, tìm kiếm và trích dẫn. Chưa cho phép công khai corpus vì có file cục bộ.
- Chưa hoàn thành rà soát ranh giới câu, tiêu đề/chú thích và hiệu đính toàn văn; các ngoại lệ marker cơ học đã ghi QA không tương đương nội dung đã được duyệt.
- Schema/manifest/biên bản gói phát hành, version/compatibility còn phải hoàn thiện. Source map và packager/QA full phát triển đã có.
- Source Android đã tích hợp corpus full; nghiệm thu đúng APK cho nhập nội dung, offline, hiển thị, hiệu năng và tương thích dữ liệu cá nhân theo [báo cáo phase](../06-quality/android-foundation.md), không dùng kết quả browser/bản sample thay thế.

Các blocker này được theo dõi cùng [lộ trình](../05-delivery/platform-and-roadmap.md) và [quản lý thay đổi](../00-governance/change-control.md). Bỏ mục “Nguồn Kinh Thánh” khỏi Cài đặt là quyết định UX; metadata và nghĩa vụ nội dung vẫn được lưu nội bộ.

Lịch sử nguyên bản: [quy trình trước hợp nhất](../history/pre-baseline-1.0/files/docs/04-chuyen-doi-pdf-mot-lan.md) và [handoff output trước hợp nhất](../history/pre-baseline-1.0/files/output/bible/README.md).

## 9. Lớp hiệu đính spacing sau phản hồi APK

Theo D-18/[ADR-005](../decisions/ADR-005-editorial-spacing-overlay.md), [ledger](../../output/bible/editorial-corrections.json) áp555sửa ở447đơn vị sau kiểm chứng raw; không đổi chữ/số/dấu câu hoặc reference. Source map giữ originalText/correction offsets và hash text hiển thị. [Audit spacing](../../output/bible/android-full/bible_content.spacing-audit.json) ghi1834ứng viên từ2422trang, còn1291chưa review. Lỗi có sẵn ở raw trước khi render Android; chưa render lại PDF để kết luận glyph nguồn hay phép trích gây khoảng trắng. Không dùng việc này đánh dấu PDF-AC-09 đã đạt.

## Phân tách tiêu đề theo font — D-20

Pipeline hiện tại đọc [pdf-typography.json](../../output/bible/pdf-typography.json), trích font từ2422trang và xác nhận visitor tái tạo đúng text/hash từng trang của raw bất biến. [Extractor](../../scripts/android/extract_pdf_typography.py) yêu cầu mật khẩu tương tác, không lưu mật khẩu. [Separator](../../scripts/android/separate_headings.py) nhận diện dòng đậm ngoài verse marker; giữ prefix, ghép dòng xuống hàng và range nghiêng kề tiêu đề. Không suy từ ý nghĩa câu chữ.

Tái lập font evidence: `python scripts/android/extract_pdf_typography.py --source D:/BB.pdf --pages all --output output/bible/pdf-typography.json` (cần pypdf và PDF nguồn; nhập mật khẩu tại prompt). Với typography đã kiểm chứng trong repo, chạy `python scripts/android/prepare_full_content.py` rồi `python scripts/android/prepare_full_content.py --output-dir app/src/debug/assets`; không cần đọc lại PDF hoặc mật khẩu. Kiểm tra bằng `python -m unittest discover -s scripts/android -p test_prepare_full_content.py -v`. Các lệnh này không build APK.

Kết quả2618section,1715dòng tiêu đề tách khỏi chính văn,6section nằm giữa câu. Runtime giữ title/anchor và offsetUTF-16; source-map lưu sectionSources, sourceSpan, headingRemovals, originalText và555spacingoverlay để tái tạo chính xác nguồn. Nội dung mục chỉ hiển thị đậm trong reader, không trở thành kết quả tìm kiếm câu hoặc nội dung lưu câu. Số sách/chương/câu ghép/nhãn vắng không đổi. Chưa hiệu đính thần học, license hoặc duyệt chính văn toàn bộ; inline notes không có bằng chứng font vẫn giữ nguyên trong câu.

## Đóng gói release local — D-28

Chạy scripts/android/prepare_release_content.py để stage canonicalJSON vào app/src/release/assets, manifestpurpose release_candidate_full_corpus. Không sửa nguyên văn, tự ghiPublicDomain hoặc thay cờapproval. Canonical/debugmanifest giữ nguyên; release manifest có source_manifest_sha256 để phát hiện stale. [ADR-010](../decisions/ADR-010-release-content-packaging.md).
