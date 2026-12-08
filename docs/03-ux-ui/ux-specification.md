# Đặc tả UX/UI — Ngôi lời: Bible Kinh Thánh

Revision tài liệu: **1.1.0**, cập nhật hiện trạng Android ngày **26/10/2026**; hợp nhất ban đầu 25/10/2026. Baseline yêu cầu giữ **NL-REQ-1.1**; phạm vi và trạng thái phê duyệt được quản lý tại [baseline](../00-governance/baseline.md).

Đây là nơi định nghĩa hiện hành cho màn hình, luồng, hành vi tương tác và trạng thái UX. Định nghĩa FR/NFR/BR thuộc [đặc tả sản phẩm](../01-product/product-specification.md); US/AC và quan hệ truy vết thuộc bộ [requirements](../02-requirements/traceability.csv). Tài liệu này không tạo một bộ yêu cầu sản phẩm hoặc AC cạnh tranh. Các giá trị thị giác định lượng thuộc [design/tokens.json](../../design/tokens.json).

## 1. Phạm vi và trạng thái thiết kế

Ngôi lời phục vụ người Việt đọc và học Kinh Thánh cá nhân, ưu tiên đọc hằng ngày, thao tác ít và dùng nội dung đã có trên thiết bị. Mở ứng dụng vào Đọc; không có màn trang chủ trung gian, đăng nhập bắt buộc hoặc yêu cầu cấp quyền để bắt đầu đọc. Bốn tab chính là **Đọc / Tìm kiếm / Đã lưu / Cài đặt**.

Tham chiếu hành vi hiện có là [prototype HTML v0.3](../../design/prototype.html), được dựng từ [fragment](../../design/prototype-fragment.html), [logic](../../design/prototype-app.js), [shell](../../design/prototype-shell.html) và [dữ liệu mẫu](../../design/prototype-data.json). Đây là prototype web có tương tác, không phải ứng dụng Android. Bốn chương minh họa gồm Sáng Thế Ký 1–2, Thi Thiên 23 và Giăng 1, tổng cộng 113 câu; danh mục có metadata 66 sách. Những con số này không xác định phạm vi chính văn của bản phát hành; nội dung production phải qua quy trình duyệt theo FR-17.

[Figma gốc](https://www.figma.com/design/HEP1h675BGTd6rVhVtn4H4) được giữ làm lịch sử thiết kế editable và đang chờ đồng bộ. Ledger ghi 22 frame và 477 reaction; chưa hoàn tất QA native Figma và chưa phản ánh các sửa đổi HTML v0.2/v0.3. Không dựng lại hoặc thay thế file này để che khác biệt. [Handoff Figma](../../design/figma-handoff.json) và [ảnh ô số chưa sửa](../../design/screens/figma-native-picker-known-issue.png) là bằng chứng lịch sử, không phải kiểm tra quyền truy cập trực tiếp hiện tại.

Android debug **`0.2.0-full`** hiện có UI Compose cho F-01–09: đọc sáng/tối, chọn đoạn, tìm kiếm, Đã lưu, Hiển thị, Cài đặt và Góp ý. Theo [ADR-004](../decisions/ADR-004-full-pdf-content.md), gói mẫu đã được thay bằng toàn bộ dữ liệu PDF: **66 sách, 1.189 chương, 31.082 đơn vị văn bản**, có 4 nhãn gộp và 15 nhãn thiếu marker được giữ thiếu. Nguồn UI là `app/src/main/java/vn/ngoiloibible/ui/`, không phải WebView hoặc file Figma. [Báo cáo Android](../06-quality/android-foundation.md) ghi build, kết quả từng run và ảnh đúng bản; code/màn hiện hữu không đồng nghĩa mọi luồng đã nghiệm thu. Sender góp ý, hiệu đính và quyền phân phối còn mở.

Các phần đã có trong HTML, Figma và Android được ghi tách biệt dưới đây. Giọng nói, audio, chuỗi ngày đọc, AI, cộng đồng, tài khoản, tô sáng, ghi chú và xuất/nhập chưa trở thành màn hình MVP chỉ vì được nhắc đến trong lịch sử. UF-05 và FR-11–14 được giữ định danh để phát triển sau theo phạm vi sản phẩm.

## 2. Hệ thống thị giác và bố cục

Hướng thị giác là một trang sách yên tĩnh: nền giấy ấm, điểm nhấn xanh rừng, chính văn serif, điều khiển sans và khoảng trắng rõ. Dùng đúng thương hiệu ngắn **Ngôi lời**, tên đầy đủ **Ngôi lời: Bible Kinh Thánh**. Dấu chấm trang trí cạnh wordmark không đổi tên sản phẩm.

| Nguồn token | Cách áp dụng |
|---|---|
| `color.light` / `color.dark` | Dùng cặp nền/chữ, divider, selected, focus và error theo ý nghĩa; không suy tương phản đạt chỉ từ màu riêng lẻ |
| `typography.reading`, `readingLineHeightMultiplier` | Mốc đọc hiện tại 20 px, giãn dòng 1,78 trong web; chính văn không dùng cỡ chữ phụ của giao diện |
| `typography.uiFamily` / `readingFamily` | Noto Sans / Noto Serif là lựa chọn trong token; prototype dùng các fallback hệ thống Segoe UI/Arial và Times New Roman. Việc đóng gói font Android phải được xác minh riêng |
| `layout.horizontalPadding` / `compactHorizontalPadding` | Giá trị hiện tại 20 / 16 logical px; prose không duy trì một chuẩn 24 px cạnh tranh |
| `layout.minimumTouchTarget` và token component | Mốc hiện tại 48; hình icon có thể nhỏ hơn vùng chạm. Khi triển khai Android dùng đơn vị và insets nền tảng đúng, không đồng nhất CSS px với dp |
| `layout.referenceFrame`, `minimumViewportWidth`, `gridColumns` | Review ở khung 390 × 844, kiểm tra từ rộng 320; lưới số hiện tại năm cột, giảm bốn dưới 350 px |
| `motion` | Hướng chuyển động ngắn, không trang trí lặp; tôn trọng giảm chuyển động. Không khẳng định mọi animation token đã được triển khai trong HTML |

Các giá trị trong bảng là mốc tại revision này; khi thay đổi định lượng, cập nhật token có thẩm quyền và kiểm tra nơi sử dụng. CSS và Figma chưa được sinh/bind hoàn toàn từ token nên cần rà soát các sai khác khi triển khai, thay vì giả định tự đồng bộ.

Nội dung đọc và danh sách là vùng cuộn. App bar, thanh chuyển chương khi đọc và bốn tab giữ vị trí trong vùng an toàn; không che chính văn hoặc nút đang thao tác. Sheet bám cạnh dưới, có tiêu đề và nút Đóng; nội dung dài cuộn trong sheet. Form giữ nút gửi trong vùng nhìn thấy, còn các trường có thể cuộn khi màn thấp hoặc bàn phím mở. Safe area production lấy từ thiết bị, không sao chép thanh trạng thái minh họa 9:41 hoặc home indicator của mockup.

## 3. Danh mục màn hình và ánh xạ

F-* là định danh màn hình/trạng thái thiết kế; giữ nguyên khi đổi tên layer hoặc vị trí file. Một F-* có thể có nhiều frame hoặc sheet minh họa, không phải thêm một tab sản phẩm.

| ID | Nội dung và lối vào | Trạng thái cần có | FR / luồng liên quan | Asset đại diện |
|---|---|---|---|---|
| F-01 — Đọc sáng | Màn mặc định; sách/chương mở picker, Lưu câu, Aa, chính văn, chuyển chương | Lần đầu, tiếp tục, câu đích, câu đã lưu, đầu/cuối nội dung, lỗi nội dung/lưu | FR-01,03–06,09–10,16; UF-01,02,04 | [Màn đọc](../../design/screens/01-reader.png) |
| F-02 — Chọn đoạn | Sheet từ địa chỉ trên màn Đọc; sách → chương → câu | Tìm sách, bước hiện tại, quay lại, đóng, nhãn gộp/thiếu; giới hạn chương mẫu chỉ thuộc HTML | FR-03,07; UF-01,03 | [Chọn đoạn HTML](../../design/screens/02-picker.png) |
| F-03 — Tìm kiếm | Tab Tìm kiếm; địa chỉ và từ khóa cùng một ô nhập | Chưa nhập, kết quả, địa chỉ sai, alias mơ hồ, nhãn gộp/thiếu hoặc lỗi gói | FR-07–08; UF-03 | [Kết quả HTML](../../design/screens/03-search.png) |
| F-04 — Đã lưu | Tab Đã lưu; địa chỉ và đoạn trích, mở lại hoặc bỏ lưu | Có mục, rỗng, lỗi ghi/xóa và thử lại | FR-09; UF-04 | [Dấu trang](../../design/screens/04-saved.png) |
| F-05 — Hiển thị | Aa trên màn Đọc hoặc Cài đặt → Hiển thị | Cỡ chữ, sáng/tối/theo hệ thống, lưu thành công/thất bại | FR-05,10 | [Hiển thị](../../design/screens/05-appearance.png) |
| F-06 — Đọc tối | Cùng màn Đọc khi giao diện tối có hiệu lực | Nội dung, câu đích, dấu trang và điều khiển như F-01 | FR-04–06,09–10 | [Đọc tối](../../design/screens/06-reader-dark.png) |
| F-07 — Không có kết quả | Trạng thái của F-03, không có tab riêng | Giữ truy vấn, gợi ý theo trạng thái không dấu, sửa và xóa riêng | FR-07–08; UF-03 | [Không có kết quả](../../design/screens/07-search-empty.png) |
| F-08 — Cài đặt | Hiển thị; Dữ liệu cá nhân; Góp ý; Về Ngôi lời; Xóa dữ liệu; footer câu kinh | Sheet thông tin, xác nhận/hủy xóa, lỗi ghi, câu/footer dài | FR-10,15,18–19; UF-06,07 | [Cài đặt](../../design/screens/08-settings.png), [footer đầy đủ](../../design/screens/11-settings-footer-live.png) |
| F-09 — Góp ý | Cài đặt → thông tin liên hệ | Chỉ câu PO và đóng; không form/send/mailto/draft | FR-18; UF-06; D-27 | Mockup form cũ chỉ lịch sử, không áp dụng D-27 |

FR-02 vẫn yêu cầu metadata nội dung/điều kiện attribution được quản lý theo đặc tả sản phẩm, nhưng **không có mục Nguồn Kinh Thánh trong Cài đặt**. Không tự thêm lại trang nguồn hoặc một vị trí attribution chưa được quyết định. Vị trí hiển thị ghi nhận bắt buộc theo giấy phép là điều kiện cần giải quyết trước phát hành; việc bỏ entry không miễn kiểm tra ấn bản và quyền phân phối. Quyết định liên quan là D-14 tại [nghiên cứu và quyết định](../01-product/research-and-decisions.md).

## 4. Điều hướng và luồng

| Luồng | Diễn biến và vị trí kết thúc | Ngoại lệ / trạng thái cần giữ |
|---|---|---|
| UF-01 — Đọc lần đầu | Mở app → vào nội dung lõi hợp lệ → F-01 → F-02 khi cần chọn đoạn → đọc | Gói lỗi dùng trạng thái FR-16; không hiện văn bản thiếu như một bộ đã đầy đủ |
| UF-02 — Tiếp tục đọc | Mở lại → câu neo gần nhất trong chương → tiếp tục; đổi font/theme không đổi tham chiếu | Native cần kiểm tra background/kill/nâng cấp; tham chiếu không còn hợp lệ không được âm thầm chuyển sang câu khác |
| UF-03 — Tìm đoạn | F-03 → địa chỉ/từ khóa → kết quả → F-01/F-06 tại đúng câu → trở lại tìm kiếm | Giữ truy vấn và vị trí danh sách; sai/mơ hồ/không có kết quả giải quyết ngay trong F-03/F-07 |
| UF-04 — Lưu dấu trang | F-01 → chọn câu/hành động Lưu câu → Lưu dấu trang → F-04 → mở lại đúng câu | Chỉ xác nhận sau ghi thành công; lỗi giữ dữ liệu trước đó và cho thử lại |
| UF-05 — Ghi chú, để sau | Giữ luồng lịch sử phục vụ FR-12/13 khi được chọn cho phiên bản sau | Chưa có màn ghi chú trong MVP; không dùng ID này cho Góp ý |
| UF-06 — Góp ý | F-08 → F-09 → nhập → kiểm tra → gửi thật khi có dịch vụ → kết quả | Prototype kết thúc tại Xem trước góp ý có nhãn chưa gửi; bản thật cần giữ nội dung khi mạng/gửi lỗi |
| UF-07 — Câu kinh ở footer | F-08 → đọc nguyên văn câu và địa chỉ ở footer | Một lựa chọn ổn định trong phiên, có thể cuộn để đọc hết; nguồn phải là corpus hợp lệ |

Chuyển tab không thay dấu trang hoặc reset đoạn đang đọc. Trở lại Đọc phục hồi câu neo/offset hợp lý; trở lại Tìm kiếm phục hồi truy vấn/vị trí. Trong sheet, quay lại của picker lùi một bước; Đóng thoát sheet về màn trước và giữ lựa chọn đọc đã có. Khi triển khai Android, nút Back hệ thống cần áp dụng cùng ý nghĩa: ưu tiên đóng sheet/bàn phím rồi mới quay màn; hành vi native này chưa được kiểm chứng bằng prototype web.

## 5. Màn Đọc, chọn đoạn và lưu câu

### Chính văn

F-01/F-06 hiển thị tên sách/chương trong bộ chọn, tiêu đề đoạn từ nguồn, số câu, chính văn và cấu trúc liên quan. Không lặp tên sách/chương thành nhiều tiêu đề lớn. Tiêu đề, ngắt đoạn và chú thích đi theo nội dung được duyệt; không tạo lời giải thích vào chính văn. Trạng thái nổi câu đích chỉ giúp nhận biết nơi vừa mở, không phải tính năng tô sáng cá nhân FR-11.

Chính văn được đọc/chọn như đoạn văn. Trong HTML, mỗi câu là `p.nl-verse` có thể chọn chữ, thay cho một chuỗi button mang toàn bộ nội dung. Chạm câu có thể mở hành động cho pointer; người dùng keyboard có lối vào rõ bằng **Lưu câu**, chọn số câu rồi mở hành động. Chọn văn bản bằng kéo không được vô tình kích hoạt lưu.

Hộp câu đã chọn chỉ có địa chỉ, nguyên văn và hành động lưu/bỏ dấu trang; **không có dòng “Kinh Thánh tiếng Việt · Bản nội dung đang thẩm định”**. Chú thích giới hạn dữ liệu của prototype được quản lý trong review/handoff; việc bỏ dòng này không có nghĩa chính văn đã được duyệt.

**Khoảng cách triển khai dữ liệu 0.2.0-full:** tiêu đề giữa chương/câu, chú dẫn và phần nhiều ngôn ngữ chưa tách hoàn toàn khỏi văn bản câu, nên reader hoặc kết quả tìm có thể còn hiển thị các dòng đó chung đơn vị. Không ghi là FR-04/FR-08/BR-04 đã đạt; cần biên tập có provenance, test không nhập heading vào chỉ mục và người nội dung duyệt theo [quy trình nội dung](../04-architecture/content-preparation.md). Không xóa dòng suy đoán để làm UI sạch hơn.

Bốn đơn vị nguồn có nhãn ghép hiển thị số/địa chỉ theo dạng `1–2`, giữ nguyên toàn bộ văn bản chung. Tra địa chỉ thuộc dải mở đúng đơn vị đó; không nhân đôi hoặc chia văn bản thành câu phỏng đoán. Mười lăm nhãn không có marker không được chọn hoặc thay bằng câu gần nhất. Các địa chỉ cụ thể nằm trong [QA dữ liệu](../../output/bible/android-full/bible_content.qa.json).

Nhãn “Có sẵn trên máy” trong prototype là minh họa trạng thái nội dung local. Trong bản Android chỉ được dùng trạng thái sẵn sàng theo FR-06/BR-07 sau khi gói hợp lệ. Nếu nội dung hỏng, không tiếp tục khẳng định sẵn sàng chỉ vì tài nguyên từng được tải.

### Chọn sách–chương–câu

Theo D-20, chạm địa chỉ mở F-02 tại bước Sách, tiêu đề “Chọn đoạn”, có ô tìm tên sách. D-20 thay entry vào Chương của D-18. Sau khi chọn sách hiện tại, chương đang đọc được đánh dấu và cuộn vào vùng nhìn thấy. Quay lại từ Chương giữ truy vấn tìm sách. Chọn sách chuyển sang Chương; chọn chương hợp lệ chuyển sang Câu; chọn câu đóng sheet, mở đúng chương và đưa câu đích vào vùng nhìn thấy. Nhãn bước, tên sách/chương và nút quay lại giúp xác định vị trí. Không điều hướng tới câu gần nhất khi tham chiếu không hợp lệ.

Các ô số có vùng chạm, khoảng cách và trạng thái chọn rõ, không chỉ đổi màu. Native Figma hiện còn lỗi instance co theo chữ, khác với lưới HTML; sửa chữa phải trên file gốc và kiểm tra ảnh sau sửa. Kích thước 52 × 48 trong repair script là đề xuất sửa các instance hiện có, không phải bằng chứng đã sửa.

Chuyển chương trước/sau dùng thứ tự corpus, kể cả biên sách; đầu/cuối bộ vô hiệu hóa thao tác vượt biên. Prototype HTML chỉ mở bốn chương mẫu: chọn chương ngoài mẫu phải báo giới hạn, không giả nội dung hoặc chuyển sang chương khác. Android 0.2.0-full đã có đủ 1.189 chương trong gói nên không dùng thông báo ngoài bản mẫu; tham chiếu thiếu thực sự phải báo đúng, không thay đoạn. Bản production còn cần toàn bộ phạm vi gói được duyệt và xử lý lỗi nội dung thật.

### Dấu trang

Gợi ý ngắn lần đầu giải thích chạm câu hoặc dùng Lưu câu; có thể ẩn, không buộc onboarding. Câu có dấu trang có chỉ báo và hành động **Bỏ dấu trang**. F-04 liệt kê địa chỉ và trích đoạn, cho mở lại đúng đích và bỏ lưu; thao tác lặp không tạo bản sao.

Phản hồi lưu phải gắn kết quả ghi thật. Khi ghi lỗi, giữ trạng thái/dữ liệu đã lưu trước đó, không báo thành công, giữ khả năng xử lý và có **Thử lại**. Thử lại phải áp dụng đúng thay đổi đang chờ, không vô tình lưu một câu khác. Lỗi bỏ dấu trang hoặc xóa dữ liệu cũng không được làm mất mục khỏi danh sách trước khi giao dịch thành công. Toast và thông báo lỗi không che điều khiển cần dùng.

## 6. Tìm kiếm và trạng thái rỗng

Ô tìm kiếm có nhãn truy cập được và ví dụ như `STK 1:1` hoặc `ban dau`; placeholder không thay nhãn. Tìm địa chỉ theo FR-07, từ khóa theo FR-08/BR-05/BR-06. Nguyên văn hiển thị giữ nguyên; chuẩn hóa Unicode/bỏ dấu chỉ phục vụ chỉ mục. Mỗi kết quả có tham chiếu và trích đoạn; phần từ khớp phải có nền vàng và chữ đậm, màu chữ tương phản cả theme tối/sáng. Ánh xạ normalization về đúng vị trí chữ/dấu gốc, không thay text. Truy vấn địa chỉ không tô giả tên sách/số như từ khóa trong chính văn.

| Trạng thái | Thông tin và hành động |
|---|---|
| Chưa nhập | Gợi ý có thật trong corpus; không hiển thị danh sách giả như lịch sử cá nhân |
| Có kết quả | Sắp theo thứ tự nguồn; chạm mở đúng câu; quay lại giữ truy vấn/vị trí |
| Địa chỉ sai | Chỉ rõ cần kiểm tra sách/chương/câu; giữ nội dung nhập; không mở câu thay thế |
| Alias mơ hồ | Hiển thị các sách phù hợp để người dùng chọn rõ; không đoán sách |
| Không có kết quả | Giữ truy vấn; gợi đổi từ/ít từ hơn hoặc kiểm tra chính tả; chỉ gợi bật Tìm không dấu khi đang tắt |
| Sửa tìm kiếm | Focus/chọn truy vấn hiện tại để sửa, không tự xóa |
| Sửa/xóa nội dung nhập | D-22 thay D-18: có đúng một icon X khi ô nhập có nội dung, xóa về gợi ý; không tự xóa truy vấn khi đổi tab |
| Chưa có chỉ mục / lỗi gói | Thông báo nguyên nhân thật và phục hồi theo FR-16; không dùng trạng thái “không kết quả” để che lỗi nội dung |

Prototype hỗ trợ một số alias mẫu STK/TT/Gi và tên tiếng Anh minh họa, cùng xử lý mơ hồ. Danh mục toàn bộ cần chủ nội dung duyệt; không coi ví dụ mẫu là glossary chuẩn cho mọi truyền thống/bản dịch. Nhãn số kết quả trong HTML còn nêu dữ liệu đang thẩm định vì đang review mẫu, không phải metadata bản dịch đã xác minh.

Đã lưu rỗng dùng thông điệp ngắn và **Bắt đầu đọc**. Không có kết quả tìm kiếm dùng **Sửa tìm kiếm**. Hai trạng thái có thể dùng chung cấu trúc thị giác nhưng không dùng sai nguyên nhân hoặc hành động.

## 7. Hiển thị, Cài đặt và dữ liệu

F-05 có mẫu chính văn, giá trị cỡ chữ, điều khiển tăng/giảm hoặc slider và ba lựa chọn **Sáng / Tối / Theo máy**. Trạng thái chọn được thông báo bằng nhãn và semantics, không chỉ icon. Mốc font web hiện hỗ trợ 16–40 px; đây là dải thử của prototype, không thay việc kiểm tra font hệ thống 200% trên Android. Chuyển font/theme giữ tham chiếu đang đọc và chỉ coi lựa chọn đã lưu sau ghi thành công.

F-08 gồm đúng các nhóm hiện hành:

- **Trải nghiệm đọc:** Hiển thị.
- **Dữ liệu & thông tin:** Dữ liệu cá nhân; Góp ý; Về Ngôi lời; Xóa dữ liệu cá nhân.
- **Footer:** một câu Kinh Thánh nguyên văn và địa chỉ; thay phần tên/tagline cũ.

Không thêm lại Nguồn Kinh Thánh theo mô tả cũ. Dữ liệu cá nhân giải thích lưu cục bộ và giới hạn khi gỡ app/đổi thiết bị; không hứa đồng bộ hoặc khôi phục tự động. Android foundation dùng vùng no-backup và cấu hình loại trừ cloud/chuyển thiết bị theo [ADR-002](../decisions/ADR-002-local-personal-state.md); vẫn cần xác minh trên thiết bị/phạm vi phát hành. Prototype standalone dùng browser storage; inline có adapter host tùy chọn lưu trạng thái. Hai bề mặt không được gộp thành tuyên bố riêng tư tuyệt đối của ứng dụng production.

Xóa dữ liệu có xác nhận, mô tả dấu trang/vị trí đọc bị xóa và chính văn được giữ. Có lối hủy rõ, không làm mất dữ liệu khi chỉ mở/hủy dialog. Lỗi ghi phải báo chưa xóa, giữ dữ liệu trước đó và cho thử lại. Không dùng việc cập nhật tài liệu hoặc thao tác thử nghiệm để xóa dữ liệu người dùng.

### Footer câu Kinh Thánh — UF-07

Footer có nguyên văn đầy đủ và dạng địa chỉ **Tên sách chương:câu**, không chỉ hiện một con số hoặc tên sách. Không cắt câu rồi trình bày như toàn văn; nội dung dài xuống dòng và có thể cuộn để xem hết. Không cần thêm carousel, nút thay câu hoặc tracking thói quen vào footer.

D-18 thay cadence cũ: mỗi lần chuyển từ tab khác vào Cài đặt chọn câu khác lần vừa hiển thị nếu pool có nhiều đơn vị. Khi đang ở Cài đặt, mở/đóng sheet, đổi chữ/theme hoặc chạm lại tab hiện tại không đổi câu. Pool một đơn vị xử lý hữu hạn. HTML lấy từ 113 câu mẫu; Android 0.2.0-full lấy từ gói PDF đầy đủ và giữ nguyên đơn vị có nhãn gộp. Gói này còn unreviewed nên chưa nghiệm thu pool footer theo điều kiện release. Bản phát hành phải lấy từ corpus được duyệt và hợp lệ theo license. HTML0.3 vẫn giữ cadence cũ làm lịch sử; không dùng nó ghi đè D-18. Không thêm ý nghĩa “câu trong ngày”. FR-19/US-13/AC-13.1–13.4 là nơi nghiệm thu yêu cầu này.

## 8. Góp ý — UF-06

D-27 ngày29/10 thay form F-09 bằng InformationSheet mở từ Cài đặt. Title “Góp ý”; body duy nhất: “Cảm ơn bạn đã góp ý, mọi chi tiết có thể gửi mail về địa chỉ anhtt.coder@gmail.com”. Có điều khiển đóng theo sheet hiện tại; không input, nút gửi, trạng thái mạng, mailto, tự mở ứng dụng ngoài hoặc lưu bản soạn. Hoạt động offline, dùng semantics/text wrapping như InformationSheet. HTML/Figma/form lịch sử giữ nguyên, chưa đồng bộ thiết kế mới và không ghi đè D-27.


## 9. Accessibility, keyboard và màn hình nhỏ

- Có tên truy cập cho input, nút icon, tab và điều khiển số; nhãn đọc là địa chỉ đủ nghĩa, không chỉ số hoặc hình.
- Giữ tab order theo nội dung; không biến toàn bộ chính văn thành các button liên tiếp. Lối Lưu câu phải dùng được bằng keyboard mà không cần chạm từng đoạn văn.
- Khi mở modal, nền không tương tác; focus ở trong dialog, không tab vào điều khiển ẩn. Đóng/Escape trong web trả focus về lối mở còn tồn tại. Android cần kiểm tra Back, TalkBack và focus trong các sheet tương ứng.
- Thông báo lỗi phải được trình đọc màn hình nhận biết; kết quả động thông báo vừa đủ, không đọc lại toàn bộ chương mỗi khi thao tác nhỏ.
- Thông tin quan trọng có chữ/dấu, không dựa riêng vào màu hoặc hover. Kiểm tra tương phản trên mọi trạng thái thực, gồm disabled, error, highlight và dark.
- Từ rộng 320, nội dung và điều khiển không tràn ngang, không thu nhỏ chữ chỉ để vừa khung; lưới số đổi cột, tên sách dài xuống dòng hoặc có cách đọc đầy đủ.
- Font lớn phải giữ hành động quan trọng, vùng cuộn và tab trong vùng an toàn. Bàn phím không che trường/nút cần thao tác trong form. Native screen-reader, 200% system font và thiết bị thật chưa có bằng chứng đạt.

## 10. Register phát hiện UX và trạng thái xử lý

UX-01–12 giữ nguyên ID từ đánh giá chuyên gia. Bảng này là trạng thái hiện hành; bản [đánh giá gốc](../history/pre-baseline-1.0/files/docs/08-danh-gia-ux-va-do-phu-requirements.md) và [lịch sử sửa v0.2](../history/pre-baseline-1.0/files/docs/09-cap-nhat-thiet-ke-sau-ux-review.md) được giữ nguyên. “Đã sửa HTML” không có nghĩa native Figma hoặc Android đã đạt.

| ID / vấn đề | HTML v0.3 | Figma / Android và điều còn mở | Bằng chứng hiện có |
|---|---|---|---|
| UX-01 — báo lưu thành công dù ghi lỗi | Đã có transaction, error và retry; giữ dữ liệu trước khi lỗi | Android AtomicFile/transaction/retry đã có; store test ghi lỗi đạt, UI retry/lifecycle đầy đủ còn mở | TEST-F-001–004; [report lỗi lưu](../../design/prototype-failure-qa.json); [native evidence](../06-quality/android-foundation.md) |
| UX-02 — ô số Figma co theo chữ | HTML không có defect này, ô có vùng chạm đã kiểm tra | Figma còn lỗi, repair chưa áp dụng; chưa QA Android | [Ảnh](../../design/screens/figma-native-picker-known-issue.png), [repair chưa áp dụng](../../scripts/figma/04-number-cell-repair.js), TEST-P-024 |
| UX-03 — UI phụ quá nhỏ | Nhãn/target được tăng | Native sync và khả năng đọc với người dùng còn mở | TEST-P-023–025, token hiện hành |
| UX-04 — chrome màn đọc lặp/tốn chỗ | Header/toolbar gọn, tiêu đề theo đoạn nguồn | Figma chưa sync; Android có header/reader native, ảnh và smoke-test; usability/layout mở rộng còn mở | [Màn đọc HTML](../../design/screens/01-reader.png), mã `renderReader`; [native evidence](../06-quality/android-foundation.md) |
| UX-05 — khó khám phá lưu câu | Có nút Lưu câu, gợi ý ngắn và lối keyboard | Chưa quan sát discoverability với người dùng cuối | TEST-P-003; không thay cho usability test |
| UX-06 — Sửa tìm kiếm xóa chữ | Sửa giữ query/focus; Xóa riêng | Figma chưa sync; Android giữ query trong UI state, một nút Xóa; chưa test luồng sửa/focus/đổi tab đầy đủ | TEST-P-009; source `ui/Screens.kt`, `ui/BibleApp.kt` |
| UX-07 — gợi ý không theo trạng thái | Copy theo chế độ không dấu, có highlight kết quả | Android có copy rỗng theo chế độ và tìm background; highlight từ khớp/đủ trạng thái UI chưa xác minh. Tiêu đề/chú dẫn còn lẫn văn bản được tìm | TEST-P-005,010; source `ui/Screens.kt`; [ADR-004](../decisions/ADR-004-full-pdf-content.md) |
| UX-08 — alias/mơ hồ thiếu | Alias và lựa chọn mơ hồ mẫu đã có | Android core có test alias/mơ hồ mẫu; glossary đủ của corpus và luồng chọn mơ hồ UI chưa nghiệm thu | TEST-P-006–008; [native evidence](../06-quality/android-foundation.md) |
| UX-09 — metadata ấn bản placeholder | Dòng modal và entry nguồn đã bỏ theo D-14; không tạo tên bản dịch giả | Android không có entry nguồn (smoke-test) hoặc dòng metadata hộp câu (source); edition/license/attribution vẫn chặn release | TEST-P-003,017; FR-02/17; D-14; [native evidence](../06-quality/android-foundation.md) |
| UX-10 — chính văn là button, focus modal | Paragraph selectable, modal inert/trap/restore đã cải thiện | Android dùng paragraph selectable và sheet native; TalkBack/system font/focus/Back chưa nghiệm thu | TEST-P-001,003,012,025; source `ui/ReaderScreen.kt`, `ui/Sheets.kt` |
| UX-11 — hai nút clear | HTML cũ có một clear custom | D-22 yêu cầu đúng một icon X khi có nội dung, thay yêu cầu bỏ X của D-18; kiểm tra native theo AC-05.5 | TEST-P-011 là lịch sử; SearchHighlightUiTest hiện hành |
| UX-12 — demo cao che tab | Preview thích ứng chiều cao | Android có scaffold/insets và ảnh reader/settings; chưa đủ màn hẹp/font lớn/bàn phím/thiết bị thật | TEST-P-023,025; [native evidence](../06-quality/android-foundation.md) |

Blocker quota công cụ Figma và phiên editor Guest được ghi trong [lần thử native](../../design/figma-revision-attempt.json); tài liệu này không gọi lại dịch vụ và không xác nhận quyền truy cập hiện tại. Pending script cũ còn nhắc trang nguồn phải được đọc cùng D-14/D-15, không áp dụng mù quáng. Chỉ đánh dấu native đã sửa khi có mutation và bằng chứng ảnh/luồng của revision tương ứng.

## 11. Bằng chứng, giới hạn và điều kiện bàn giao

[Report chính](../../design/prototype-qa.json) ghi 25 nhóm và [report lỗi lưu](../../design/prototype-failure-qa.json) ghi 4 nhóm đạt với cùng SHA-256 HTML `c8a2240f70c77e93929faa6b3452b10f8e79e6c796a71030a91dc513a985299c`. Đây là kết quả browser đã có, không phải test vừa chạy lại trong hợp nhất tài liệu. Quy tắc đặt TEST-P/TEST-F, test foundation đã chạy và nhóm nghiệm thu rộng TEST-A còn NOT_RUN nằm tại [verification](../06-quality/verification.md).

[Archive sample](../../reports/history/android-0.1.0-sample.manifest.json) bảo toàn 25 JVM + 12 fixture + 9 instrumentation đạt trên 4 chương/113 câu; không dùng summary hiện hành làm chứng cứ cho build cũ. Bản full có 31 JVM và 31 Python test đã chạy đạt riêng. [Run native full đầu](../../reports/history/android-0.2.0-full-run1-failed.manifest.json) ghi 12 đạt/1 lỗi do các UI test dùng chung vị trí đọc đã lưu; test isolation được sửa trước rerun, không sửa corpus để làm assertion đạt.

Sau khi tách state giữa từng UI test, run `0.2.0-full` đã có **31 JVM + 31 Python + 13 instrumentation = 75 test đạt**, lint 0 lỗi/6 cảnh báo. Native chạy trên API 35 với chế độ máy bay, kiểm tra loader có toàn bộ sách/chương và UI mở Khải Huyền 22:21, Thi Thiên 119:176, Gióp 39:1–2 cùng đọc/tìm/Cài đặt. [Báo cáo Android](../06-quality/android-foundation.md) và [summary máy đọc](../../reports/android/native-summary.json) giữ case names/build/hash/version cụ thể; đây không phải review bằng mắt mọi câu hoặc mọi đường điều hướng.

Ảnh [Đọc](../../reports/android/screens/reader.png), [Cài đặt đầu trang](../../reports/android/screens/settings-top.png), [footer](../../reports/android/screens/settings.png) và [chương cuối](../../reports/android/screens/last-chapter.png) chứng minh composition của build/run được ghi trong report. Không mở rộng kết quả này thành đủ accessibility, hiệu năng, hiệu đính hoặc AC toàn MVP.

Các viewport được report là 320 × 640, 360 × 640, 390 × 844 và 736 × 1100; test kiểm tra font web tới 40 px. Report không chứng minh hiệu năng corpus đầy đủ, chính văn đã hiệu đính, quyền phân phối, offline Android, database durability, recovery/nâng cấp, 200% system font hoặc người dùng cuối hoàn thành tác vụ. Các report v0.1/v0.2 trước đây dùng đường dẫn bị ghi đè; lịch sử chỉ giữ claim/hash đã ghi, không tạo lại một snapshot test cũ như bằng chứng mới.

Trước bàn giao native cần chốt/kiểm tra: attribution hợp lệ không khôi phục entry đã bỏ; glossary tên sách; corpus đã duyệt; font và safe area Android; sender thật và chính sách dữ liệu góp ý; lifecycle/durability; accessibility và tác vụ đọc → chọn → tìm → lưu → mở lại với người dùng. Đánh giá chuyên gia không được đổi thành kết quả phỏng vấn. Vấn đề mới vào register có evidence và liên kết requirement/change; thay đổi phạm vi đi qua [change control](../00-governance/change-control.md).

## 12. Delta PO ngày26/10 — D-18 / CHG-005

Nhãn trình cài đặt và launcher: **Ngôi lời Bible Kinh Thánh**. Tên sản phẩm trong nội dung/tài liệu giữ **Ngôi lời: Bible Kinh Thánh**. Nhãn góc phải **Bản nội bộ** chỉ phân biệt APK phát triển, không chỉ dữ liệu mẫu và không chứng nhận release. PO hỏi ý nghĩa; chưa yêu cầu bỏ nhãn này.

Chạm trực tiếp câu phải mở sheet địa chỉ/chính văn/Lưu dấu trang; helper đúng: `Chạm vào câu để lưu dấu trang, hoặc chọn “Lưu câu”.` Lối **Lưu câu** vẫn hoạt động, giữ chọn chữ khi nhấn giữ. Không thêm metadata vào sheet câu.

Nội dung sheet **Về Ngôi lời** dưới đây được PO cung cấp, không phải trích dẫn Bible do agent tự đối chiếu hoặc sửa tham chiếu:

> Ngôi lời: Bible Kinh Thánh
>
> Đừng để ai lừa dối anh em bằng bất cứ giá nào, vì sự bội đạo phải đến trước và người gian ác, đứa con của sự hủy diệt, phải xuất hiện - 2 Tê 2:1~3
>
> Bản phát triển là ứng dụng giúp bạn tránh xa sự bội đạo, vì sự hủy diệt sẽ xảy ra khiến bạn không thể tưởng tượng được, liệu bạn có thể vượt qua để đón nhận sự cứu rỗi?

Đánh giá picker là quyết định UX của coding agent theo yêu cầu PO xác nhận/khôi phục ngữ cảnh: ưu tiên tác vụ chuyển chương gần vị trí hiện tại, vẫn có Chọn sách khác và tìm kiếm. Chưa có usability test người dùng thật để định lượng cải thiện. [Compose lazy lists](https://developer.android.com/develop/ui/compose/lists) hỗ trợ giữ/điều khiển vị trí; đây là cơ chế kỹ thuật, không phải bằng chứng người dùng.

## 14. Delta D-20 — tiêu đề, số câu, picker và icon

Tóm tắt/chú thích dạng tiêu đề mục được hiển thị **đậm**,18sp/26sp; không làm đậm tùy tiện chú thích nội tuyến chưa phân loại. Ví dụ Dân số ký1: “Chuẩn bị ra đi (1:1 – 10:10)” và “Kiểm tra dân số” trước câu1, “Bộ tộc Lê-vi” trước câu47. Giữ dấu gạch của nguồn. Những mục nằm giữa câu dùng offsetUTF-16, không đoán vị trí bằng dấu chấm. Số câu tăng1sp từ labelSmall12sp thành13sp và FontWeight.Bold; vẫn theo scale hệ thống.

F-02 mở bước Sách “Chọn đoạn” với ô tìm; bước Chương chỉ xuất hiện sau chọn sách. Đây là yêu cầu PO thay khuyến nghị trước, không phải kết quả usability study. [Icon Bible](../../design/app-icon/icon.svg), [preview](../../design/app-icon/preview.png) là vector outline gắn manifest Android, adaptiveicon nền xanh/giấy. Chữ Bible nằm trong artwork; application label vẫn “Ngôi lời Bible Kinh Thánh”. Các thay đổi mới chưa được build/kiểm tra trên launcher thật theo yêu cầu PO.

## 15. D-22 / CHG-009 — đồng bộ chi tiết prototype theo PO

Nguồn26/10/2026: user yêu cầu bổ sung vào bản APK đang build. F-01 thanh cuối trang có Chương N ở giữa hai nút. F-02 dùng ba bước đồng thời 1 Sách / 2 Chương / 3 Câu, chỉ bước hiện tại nổi bật, thay nhãn1/3. F-03 có đúng một X trong ô khi có nội dung; xóa đưa về danh sách gợi ý. GỢI Ý TÌM KIẾM chỉ ở trạng thái truy vấn trống, gồm ban dau, TT 23:1, Giăng 1:1 theo prototype; chạm gọi cùng ChangeQuery và tìm corpus thật, không giả kết quả. Gợi ý wrap trên màn hẹp.

F-06/Aa đối chiếu [ảnh prototype](../../design/screens/05-appearance.png) và showAppearance trong prototype-app.js: mô tả, khung verse/địa chỉ, hàng Cỡ chữ + giá trị, A−/slider/A+, ba ô icon Sáng/Tối/Theo máy, nút Xong có check. Android dùng sp thay CSSpx để tôn trọng scale hệ thống; min16/max40 và hành vi lưu giữ nguyên. Theme có labelSmall12sp nên D-20 tăng1sp thực tế là13sp; sửa số11→12 nhầm trong tài liệu trước, không đổi code tăng1sp. Source cũ giữ tại snapshot1.1.3; HTML/Figma không sửa.

## 16. D-23 — mã sách, lịch sử thật và thứ tự kết quả

[Catalogue đã duyệt](../02-requirements/book-abbreviations.csv) là nguồn mã66sách; UI sinh Tên (MÃ), giữ raw/source name/IDs. Áp dụng F-01/02/03/04/05/06preview/08footer và thông báo lỗi có tên sách. Nhập tên đầy đủ, mã,1 CO hoặc label đầy đủ đều phân giải được; alias cũ không bỏ. Không chèn mã vào chính văn.

F-03 thay3chip mẫu bằng lịch sử local tối đa3mục. Không có lịch sử thì ẩn cả nhãn; khi có, mới nhất trước. IME Search/Done (Enter/check) lưu và ẩn bàn phím; tự tìm khi gõ vẫn giữ. Mở kết quả và chạm lịch sử cũng ghi nhận, X chỉ xóa ô. Chuẩn hóa khoảng trắng/Unicode/hoa thường để chống trùng, không tự gộp truy vấn khác dấu vì chế độ giữ dấu có thể trả kết quả khác. Chỉ publish lịch sử sau AtomicFile thành công, lỗi có retry chung. Clear personal data xóa cả lịch sử.

Giữ AND nguyên từ hiện tại, không lọc exact phrase. Câu có đủ cụm đúng thứ tự/liền nhau lên trước; xuống dòng hoặc nhiều khoảng trắng tương đương một phân cách, dấu câu vẫn literal. Trong từng nhóm giữ canonical order. Highlight vẫn tô các từ khớp như trước; không tự đổi thành exact-phrase-only. Đây là quyết định cuối PO thay phương án exact phrase đã thảo luận nhưng chưa code/build. Source mới chưa build Android; ảnh0.1.0-dev trước không chứng minh delta này.

## 17. D-24 — email bắt buộc và helper theo prototype hiện có

F-09 email bắt buộc; label Email (bắt buộc), bỏ trống báo Vui lòng nhập email., sai định dạng báo kiểm tra địa chỉ. Không gọi submit khi sai, không mất bản soạn. Core/backend chặn empty dù bypass UI. Reply-To là email người góp ý, To vẫn mailbox PO. Phản hồi HTML/không JSON báo Kênh góp ý hiện chưa sẵn sàng thay generic JSON exception; không báo gửi thành công giả.

F-01 copy helper thực tế trùng prototype; phần còn thiếu là container/icon/X và persist. [Evidence trích nguồn](../../reports/feedback/20261026-required-email/prototype-hint-evidence.json) giữ hash/CSS/hành vi từ ngoi-loi-prototype.html ngoài repo, không đổi original HTML/Figma. Android dùng khung nền mềm bo góc, bookmark16dp, copy13sp/19.5sp, X vùng chạm48dp, nhãn accessibility Ẩn hướng dẫn lưu câu. Ẩn sau X hoặc bookmark transaction thành công và nhớ bằng optional state field; header item vẫn tồn tại để không làm lệch reading anchor. Source mới chưa build theo PO, không nhận là đã QA native.

## 18. D-25 — giao diện sáng theo prototype hiện có

Nguồn: PO bổ sung yêu cầu màu sáng giống prototype sau D-24. [Static audit](../../reports/ux/20261026-light-palette/summary.json) giữ source hash và24đối chiếu role với CSS. Palette hiện hành: nền giấy #F7F4ED; surface #FFFEF9; chữ #233A32; chữ phụ #5C6B62; primary #1F4B3E; on-primary #FFFEF9; selected/hint-soft #E2EBDF; đường viền #DCDDD3; lỗi #9E342B; scrim #09201670.

Native override rõ Material3 light roles để không kế thừa palette mặc định khác: surface containers theo surface/soft, tertiary theo xanh, inverse theo xanh/on-green. SurfaceTint dùng cùng surface để phép phủ elevation không đổi màu nền. Navigation light tonalElevation0 và selected/muted colors rõ; fields light nền surface/viềnline/focusxanh; rows sách/ambiguous nền giấy; chip lịch sửsurface/xanh; hintsoft; picker circle chưa chọnpaper/line. DarkColorScheme giữ nguyên; helpers dark trả defaults như trước.

design/tokens.json0.3 và assets HTML/Figma gốc giữ nguyên. D-25 ghi rõ mapping component native theo CSS hiện tại, gồm viền ô nhập dùng --nl-line #DCDDD3 thay controlBorder#77877B trong token cũ. Không tự đổi mã màu gốc bằng trí nhớ. SearchHighlight là ngoại lệ có nguồn: CSS prototype mark dùng softgreen nhưng FR-08/PO đã chốt vàng/đậm; giữ vàng/đậm cho kết quả vì D-25 được hiểu là palette giao diện sáng chung, không đổi ý nghĩa đánh dấu tìm kiếm. Chưa build Android hoặc so pixel trên thiết bị; không tuyên bố đạt màu render/accessibility.
