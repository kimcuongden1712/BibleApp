# Đặc tả kỹ thuật BibleApp

Thuộc baseline sản phẩm **NL-REQ-1.1**, ngày 25/10/2026; hiện trạng triển khai cập nhật **26/10/2026**. Nền tảng sản phẩm: **Android**. Tên hiển thị: **Ngôi lời: Bible Kinh Thánh**.

Tài liệu này là nơi quản lý hiện trạng kỹ thuật và hợp đồng triển khai. Phạm vi sản phẩm được quản lý tại [đặc tả sản phẩm](../01-product/product-specification.md) và [backlog](../02-requirements/backlog.md); bố cục và tương tác tại [đặc tả UX](../03-ux-ui/ux-specification.md). Những lựa chọn ghi **chờ quyết định** chưa trở thành công nghệ đã chọn.

## 1. Trạng thái hiện tại đã kiểm chứng

| Phần | Hiện trạng và bằng chứng |
|---|---|
| Ứng dụng Android | Đã có project `:core`/`:app`, Kotlin/Compose và Gradle wrapper; source hiện cấu hình debug `0.4.0-full` tích hợp toàn bộ corpus. Kết quả build/kiểm thử đúng phiên bản nằm tại [báo cáo phase](../06-quality/android-foundation.md); chưa nghiệm thu toàn MVP hoặc phát hành công khai |
| Prototype web | HTML/CSS/JavaScript thuần; nguồn chia thành markup/style, logic, dữ liệu mẫu và wrapper. Bản dựng đang có revision `0.3.0` |
| Nội dung Android hiện hành | 66 sách/1.189 chương, 31.082 đơn vị text bao phủ 31.086 nhãn số, gồm 4 nhãn gộp; 15 nhãn không xuất hiện trong thân nguồn được giữ là khoảng trống. Trạng thái `full_corpus_unreviewed`, không phải nội dung được duyệt phát hành |
| Dữ liệu mẫu lịch sử | HTML/Figma và fixture cũ vẫn giữ 4 chương/113 câu; không dùng số này làm phạm vi dữ liệu Android hiện hành |
| Chuẩn bị nội dung | [Packager full](../../scripts/android/prepare_full_content.py) đọc raw/structured có checksum, bảo toàn dòng/ký tự và tạo runtime asset, manifest, QA/source map riêng; không sửa nguồn cũ |
| Tìm kiếm | Native `core/BibleSearch.kt` chuẩn hóa/cache token trong bộ nhớ trên corpus full; Unicode/không dấu, token khoảng trắng BR-05, địa chỉ/alias mơ hồ và tham chiếu trong nhãn gộp. Danh mục alias/chỉ số hiệu năng toàn corpus vẫn cần nghiệm thu |
| Lưu cá nhân | Native `PersonalStateStore` dùng AtomicFile/schema 1 trong `noBackupFilesDir`, tách theo edition; backup cloud/D2D bị loại trừ theo [ADR-002](../decisions/ADR-002-local-personal-state.md). Prototype vẫn dùng browser localStorage riêng |
| Góp ý | Giữ form đã duyệt; Android/Apps Script code có theo ADR-006, recipient đã chốt; endpoint Google/OAuth và gửi thật chưa kích hoạt. Không báo thành công giả |
| Figma | File native gốc và ledger/screenshot còn được giữ. Chưa đồng bộ các sửa UX/v0.3; có lỗi ô số và giới hạn công cụ đã ghi nhận |
| Kiểm tra | [Báo cáo phase](../06-quality/android-foundation.md) và [native summary](../../reports/android/native-summary.json) quản lý kết quả đúng APK/source/data hash; không chuyển kết quả bản sample sang bản full. Browser evidence là lớp lịch sử riêng; chưa nghiệm thu thiết bị thật/toàn MVP |
| Git | Kiểm tra lại 26/10/2026 vẫn báo không phải Git repository; không xác định commit/branch hoặc tracked/untracked, không tự init/commit/push |

[Quan sát audit](../audits/2026-10-25/observations.json) mô tả thời điểm trước khi coding, không đại diện hiện trạng native. [Bản gốc trước hợp nhất](../history/pre-baseline-1.0/manifest.json) dùng để bảo toàn lịch sử. Hiện trạng native dựa trên [source/build/test evidence](../../reports/android/native-summary.json), không suy ra từ mockup.

## 2. Công nghệ và phụ thuộc thực tế

| Vai trò | Đang có | Giới hạn tái lập |
|---|---|---|
| Android foundation | Kotlin 2.2.10, Compose BOM 2025.09.01, AGP 9.0.1, Gradle 9.1.0; min SDK 26, compile/target 36; JVM bytecode 17 | Lựa chọn kỹ thuật được ghi tại [ADR-001](../decisions/ADR-001-native-android-foundation.md); build đã chạy với JDK 25.0.4.1, wrapper có checksum và dependency lockfiles |
| Lưu native | Android AtomicFile/schema 1 trong `noBackupFilesDir`; không dùng Room/SQLite | [ADR-002](../decisions/ADR-002-local-personal-state.md); migration/gói toàn bộ và ma trận vòng đời chưa nghiệm thu đầy đủ |
| Nội dung debug hiện hành | Python stdlib dựng corpus full từ structured/pages bất biến; schema `full-development-1`, edition `bb-full-81c0c4553133-v1`; asset runtime 7.710.386 byte | [ADR-004](../decisions/ADR-004-full-pdf-content.md) mở rộng ranh giới debug của ADR-003; QA/source-map ở output, build release vẫn bị chặn |
| Chạy prototype | Trình duyệt hỗ trợ JavaScript hiện đại, CSS `light-dark`, `inert`, `findLast`, localStorage | Chưa định nghĩa ma trận trình duyệt được hỗ trợ; không phải lựa chọn WebView cho Android |
| Icon prototype | Lucide UMD được chép vào `design/assets/lucide.min.js`, kèm [giấy phép](../../design/assets/lucide-LICENSE) | Build vẫn chép nguồn thư viện từ đường dẫn runtime cục bộ, không có package lock của dự án |
| Trích PDF | Python + `pypdf`; manifest ghi phiên bản công cụ lúc trích là `6.10.0` | Chưa có tệp pin phụ thuộc Python; phiên bản manifest là bằng chứng lần chạy, không phải lockfile |
| Dựng cấu trúc | Python standard library; parser `0.1.1` | Quy tắc gắn với bố cục nguồn PDF đang có |
| Build web | `scripts/build_prototype.py`, Python standard library | Đường dẫn thư mục inline và thư viện icon được đóng cứng theo máy hiện tại |
| Kiểm tra web | Node.js, Playwright, Chrome headless | `require()` Playwright và executable Chrome là đường dẫn tuyệt đối trên Windows |
| Ảnh tổng quan | Python + Pillow; font Times/Segoe UI của Windows | Chưa có cấu hình font/đường dẫn đa nền tảng |
| Figma | Script dùng Plugin API, ledger và ID file/node | Có phụ thuộc dịch vụ và phiên quyền truy cập; không cần để đọc tài liệu hoặc mở prototype standalone |

Kiểm kê ban đầu chưa có Android build configuration; hiện đã có Gradle wrapper/configuration và dependency lockfiles cho foundation native. Kotlin/Compose và AtomicFile là quyết định triển khai trong phạm vi coding được giao, không phải lựa chọn PO đã ghi trong lịch sử. Chưa có CI, release signing hoặc database Room/SQLite. Figma không tham gia runtime/build native.

## 3. Ranh giới mã hiện tại

| Tệp | Trách nhiệm | Quan hệ |
|---|---|---|
| [BibleModels.kt](../../core/src/main/kotlin/vn/ngoiloibible/core/BibleModels.kt), [BibleSearch.kt](../../core/src/main/kotlin/vn/ngoiloibible/core/BibleSearch.kt) | Model/tham chiếu, toàn vẹn dữ liệu, điều hướng, chọn footer và tìm kiếm thuần Kotlin | Module `:core`; có JUnit tests, không cần Android SDK khi dùng `-PcoreOnly=true` |
| [MainActivity.kt](../../app/src/main/java/vn/ngoiloibible/MainActivity.kt), [BibleViewModel.kt](../../app/src/main/java/vn/ngoiloibible/BibleViewModel.kt), [AppState.kt](../../app/src/main/java/vn/ngoiloibible/AppState.kt) | Khởi động, state/action, đọc dữ liệu, giao dịch lưu và retry | Compose UI → ViewModel → loader/store; chỉ cập nhật dữ liệu đã lưu sau khi ghi thành công |
| [BibleContentLoader.kt](../../app/src/main/java/vn/ngoiloibible/data/BibleContentLoader.kt), [PersonalStateStore.kt](../../app/src/main/java/vn/ngoiloibible/data/PersonalStateStore.kt) | Kiểm checksum/schema/counts/đủ chương corpus full; lưu trạng thái cá nhân tách edition | Chính văn read-only tách file state; giữ tham chiếu chưa giải được và nhãn gộp đúng nguồn |
| [ui/](../../app/src/main/java/vn/ngoiloibible/ui/) | Bốn tab, reader, settings, sheets, theme | UI native; HTML/Figma là nguồn tham khảo riêng |
| [prepare_full_content.py](../../scripts/android/prepare_full_content.py) | Derive toàn bộ chương/đơn vị text, giữ source spans, nhãn gộp và khoảng trống | Không hiệu đính hoặc cấp quyền; [QA](../../output/bible/android-full/bible_content.qa.json) và [source map](../../output/bible/android-full/source-map.json) ngoài APK |
| [prepare_sample_content.py](../../scripts/android/prepare_sample_content.py) | Công cụ fixture 4 chương cũ được bảo toàn | Không phải packager dữ liệu Android hiện hành |
| [prototype-fragment.html](../../design/prototype-fragment.html) | Markup và CSS của thiết kế; điểm chèn DATA/APP | Được ghép với fixture và app JS |
| [prototype-app.js](../../design/prototype-app.js) | Điều hướng, đọc, tìm, lưu, theme, modal, settings, form góp ý | Đọc fixture và điều khiển DOM; browser storage |
| [prototype-data.json](../../design/prototype-data.json) | Bản dữ liệu mẫu đọc được bằng công cụ phổ thông | Có metadata nguồn/source pages; native preparation chỉ kiểm/chép fixture, chưa tái lập quá trình chọn/hiệu đính mẫu ban đầu |
| [prototype-data.js](../../design/prototype-data.js) | Gán fixture vào `window.NGOI_LOI_DATA` | Bản build đọc tệp JS này; audit xác nhận tương đương JSON |
| [prototype-shell.html](../../design/prototype-shell.html) | Trang bao standalone, viewport và icon cục bộ | Chèn fragment đã ghép |
| [prototype.html](../../design/prototype.html) | Bản sinh để review | Chỉnh nguồn rồi build; tránh tạo một đặc tả logic thứ hai trong tệp sinh |
| [build_prototype.py](../../scripts/build_prototype.py) | Ghép nguồn và chép icon | Ghi HTML standalone và bản inline ở ngoài workspace |
| [extract_pdf_text.py](../../scripts/extract_pdf_text.py), [structure_bible_text.py](../../scripts/structure_bible_text.py) | Công cụ chuẩn bị nội dung nội bộ | Không phải màn nhập PDF của người đọc |

Không có dịch vụ đồng bộ cá nhân. Tìm kiếm, điều hướng và dấu trang trong bản mẫu không gọi Bible API. Các script Figma là công cụ tạo/sửa thiết kế có tác động ngoài repository; không chạy lại để xây ứng dụng.

## 4. Luồng dữ liệu hiện tại

1. PDF nguồn → `extract_pdf_text.py` → `bb.pages.jsonl`, `bb.raw.txt`, manifest.
2. JSONL theo trang → `structure_bible_text.py` → `bb.structured.json`, `bb.reading.txt`, báo cáo cấu trúc.
3. Một số chương mẫu → fixture JSON/JS → app JS → DOM đọc/tìm/lưu. Bước tạo fixture chưa có script tái lập đầy đủ trong repository; giữ dấu vết trang nguồn và không xem fixture là bộ dữ liệu đã nghiệm thu.
4. Thao tác lưu → snapshot browser → `localStorage`. Khi ghi lỗi, thay đổi giao dịch không được báo thành công; giữ dữ liệu đã lưu và cho thử lại.
5. Góp ý đang soạn → bộ nhớ phiên → xem trước. Prototype không gửi ra ngoài và không ghi email/nội dung góp ý vào localStorage.

Luồng native hiện hành: `bb.pages.jsonl` + `bb.structured.json` bất biến + catalog tên sách → `prepare_full_content.py` → `bible_content.json`/manifest trong debug assets → `BibleContentLoader` → `BibleContent`/`BibleSearch` → ViewModel → Compose. Toàn bộ 1.189 chương quan sát có text; không còn dùng 4 chương mẫu cho native. `source-map.json` giữ vị trí dòng/cột, marker gốc, prefix và hash thân chương ngoài APK để không nhân đôi corpus trong bộ nhớ.

State cá nhân → ViewModel tuần tự hóa giao dịch → `PersonalStateStore`/AtomicFile → `noBackupFilesDir`; khi lỗi giữ state thành công trước đó và cho retry đúng thay đổi. Edition full khác sample để không tự remap dữ liệu cá nhân giữa hai tập nội dung. Góp ý native chỉ giữ draft trong phiên UI, chưa có transport.

Luồng tạo dữ liệu phát hành và hợp đồng truy vết nằm tại [chuẩn bị nội dung](content-preparation.md). Corpus full hiện vẫn là gói phát triển được gắn nhãn chưa duyệt, không phải bản sạch đã phát hành. Các heading/chú thích giữa chương còn trong text; không suy đoán loại bỏ và chưa chứng nhận chúng là chính văn để trích dẫn độc lập.

## 5. Mô hình dữ liệu đang có

### 5.1 Fixture và trạng thái prototype

| Cấu trúc | Các trường thực tế tiêu biểu | Ý nghĩa |
|---|---|---|
| `books[]` | `id`, `name`, `chapters` | Danh mục đủ 66 sách quan sát; không có chính văn cho mọi chương |
| `chapters[]` | `bookId`, `bookName`, `chapter`, `title`, `verses`, `sections`, `sourcePages`, `status` | Bốn chương mẫu |
| `verses[]` | `number`, `text`, `sourcePages` | Ranh giới câu fixture; chưa được chứng nhận phát hành |
| `sections[]` | `title`, `beforeVerse` hoặc `withinVerse`/`placement`, nguồn trang/dòng khi có | Tách tiêu đề được xem xét cho mẫu; không phải quy tắc đã áp cho toàn bộ corpus |
| `source` | `status`, `file`, `sha256`, `pageCount`, `note`, `layoutRules`, `sampleChapterCount`, `sampleVerseCount` | Provenance và giới hạn mẫu |
| Snapshot cá nhân | `bookId`, `chapter`, `verse`, `readerOffset`, `focusedVerse`, `searchScroll`, `font`, `theme`, `fold`, `saved`, `hintDismissed` và `tab` | Lưu bằng khóa `ngoi-loi-prototype-v1`; query được ghi rỗng, app mở lại vào Đọc |
| `saved[]` | Chuỗi `bookId:chapter:number` | Khóa mẫu trong một nguồn; chưa bao gồm mã ấn bản/phiên bản nội dung |
| Bản soạn góp ý | `type`, `message`, `email` | Bộ nhớ phiên; mất khi tải lại trang |

Tên sách/ngôn ngữ không thay thế danh tính ấn bản. Không sử dụng khóa dấu trang prototype làm định danh native cuối cùng khi chưa xác định edition, nhãn tham chiếu và chính sách tương thích nội dung.

### 5.2 Corpus full phát triển hiện hành

`bible_content.json` giữ `books`, toàn bộ `chapters`, `source` và edition ID riêng. Mỗi đơn vị có `number`, `endNumber`, `text` nguyên trạng xuống dòng và `sourcePages`. Với 4 nhãn gộp, một đơn vị giữ nguyên text chung; truy cập nhãn thành phần phải tìm đúng đơn vị, không nhân bản/chia đoán text. 15 nhãn vắng mặt không được tạo text thay thế. D-20/ADR-007 phân tách prefix và heading đậm theo font nguồn thành2618sections;6section giữa câu dùng placement=at_offset/offsetUTF-16, model/loader kiểm anchor và biên text. Inline notes chưa có bằng chứng font giữ nguyên. Nguồn mới chưa build Android theo PO; xem pending-source-changes.

Các marker spacing sửa danh tính ở hai vị trí và bảy false candidates được giải thích bằng anchor dòng nguồn trong [QA](../../output/bible/android-full/bible_content.qa.json). [Source map](../../output/bible/android-full/source-map.json) hỗ trợ dựng lại nguyên văn từng chương; checksum/dòng đúng là bằng chứng kỹ thuật, không thay duyệt nội dung.

### 5.3 Hợp đồng lưu native và phần đã thực hiện

Các trách nhiệm sau phục vụ FR về tiếp tục đọc, dấu trang, hiển thị và dữ liệu cá nhân. Foundation đã chọn AtomicFile/schema 1 theo ADR-002: khóa edition riêng, tham chiếu `bookId:chapter:verse`, font/theme/fold/dấu trang/câu neo; không lưu query hoặc draft/email góp ý. Model full giữ khoảng nhãn `number`–`endNumber`; dạng nhãn khác và migration gói nội dung phát hành còn mở. Đây vẫn là hợp đồng nghiệm thu, không phải mọi mục dưới đã có evidence đầy đủ:

- Chính văn đã duyệt tách với dữ liệu cá nhân. Xóa dấu trang/vị trí đọc không xóa gói Kinh Thánh.
- Tham chiếu lưu đủ danh tính ấn bản, đơn vị nội dung và phiên bản cần thiết cho kiểm tra tương thích. Nhãn câu giữ nguyên theo nguồn, không ép mọi nhãn thành số nguyên nếu nguồn khác dạng.
- Chỉ báo lưu thành công khi bộ lưu xác nhận. Ghi lỗi giữ dữ liệu thành công trước đó, thông báo có thể hiểu và cho thử lại đúng thay đổi.
- Lưu và khôi phục câu neo/vị trí đọc sau vòng đời ứng dụng; kiểm tra khi đổi cỡ chữ và quay lại từ tìm kiếm. Tham chiếu không còn hợp lệ được giải thích và cho người dùng chọn lại.
- Nâng cấp schema hoặc gói nội dung phải có cách nhận diện phiên bản, migration, kiểm tra toàn vẹn và khôi phục theo quyết định kỹ thuật được ghi nhận trước khi phát hành.
- Backup của hệ điều hành, chuyển thiết bị và hành vi khi gỡ ứng dụng phải được xác định; không hứa phục hồi dữ liệu khi chưa có cơ chế và kiểm thử.

Mục tiêu và phép đo NFR chỉ được sao chép vào test plan bằng tham chiếu đến yêu cầu chuẩn; không suy ra browser localStorage đã đáp ứng độ bền native.

## 6. Trách nhiệm logic cho ứng dụng Android

Đây là ranh giới trách nhiệm để giao việc và kiểm thử; các file thực hiện foundation được dẫn ở mục 3. Yêu cầu sản phẩm không phụ thuộc việc thay framework trong tương lai, nhưng thay đổi kỹ thuật phải ghi ADR và kiểm tra ảnh hưởng:

| Trách nhiệm | Đầu vào/đầu ra và điều kiện |
|---|---|
| Đọc và điều hướng | Hiển thị đúng tham chiếu; chọn sách–chương–câu; chuyển chương và phục hồi vị trí |
| Truy cập nội dung | Cung cấp gói được duyệt, metadata, cấu trúc, thứ tự và trạng thái toàn vẹn; không tự thay chính văn |
| Tìm kiếm | Truy vấn từ khóa/địa chỉ → kết quả có tham chiếu; alias mơ hồ cần chọn rõ; chỉ mục tương thích đúng phiên bản gói |
| Dữ liệu cá nhân | Dấu trang, câu neo và tùy chỉnh bền vững; thao tác xóa đúng phạm vi; xử lý lỗi ghi |
| Giao diện và tiếp cận | Theme, cỡ chữ theo nền tảng, focus, ngữ nghĩa điều khiển và safe area; kiểm thử thiết bị thật |
| Góp ý FR-18 | Thu nhận nội dung/email bắt buộc theo D-24; gửi khi có mạng đến nơi nhận đã cấu hình; giữ nội dung khi lỗi; thông báo thành công sau xác nhận dịch vụ |
| Câu footer FR-19 | Lấy một đơn vị câu từ gói nội dung và hiển thị nguyên văn cùng sách/chương/câu; không cần mạng |
| Cấu hình gói và phiên bản | Định danh build/schema/content; kiểm tra tương thích, lỗi gói và migration theo quyết định kỹ thuật |

Đọc, tìm, dấu trang và tùy chỉnh phải sử dụng được offline theo phạm vi sản phẩm. Mất mạng của góp ý không được chặn những chức năng này. Theo D-18, ViewModel chọn footer khác lần trước khi chuyển từ tab khác vào Cài đặt; recomposition/mở sheet/chạm lại tab hiện tại không chọn lại. Corpus một đơn vị không lặp vô hạn. HTML cũ giữ cadence theo phiên như artifact lịch sử.

## 7. Quyền riêng tư, bảo mật và giấy phép

- [AndroidManifest](../../app/src/main/AndroidManifest.xml) foundation không khai báo INTERNET, danh bạ, vị trí hoặc micro; chưa có analytics/backend. Backup cloud/D2D được loại trừ và personal state đặt trong `noBackupFilesDir`. Kiểm tra lưu lượng và privacy trên bản release vẫn phải thực hiện khi có tích hợp mới.
- Bản standalone dùng asset cục bộ. Adapter tùy chọn `window.openai.widgetState`/`setWidgetState` của bản inline có thể lưu screen/theme/font và book/chapter/verse vào host. Tài liệu không áp tuyên bố “không dữ liệu ra ngoài” cho mọi bề mặt review. Adapter này chưa được chọn làm tích hợp Android.
- Không đưa chính văn đang đọc, lịch sử đọc, ghi chú hoặc nội dung góp ý vào log mặc định. Chưa chọn analytics/crash service. Mỗi tích hợp mới phải có mục đích, dữ liệu, quyền và quyết định được ghi nhận.
- Email góp ý là tùy chọn. Nơi nhận, lưu giữ, phản hồi và việc gửi lại là quyết định còn mở; không dùng địa chỉ cá nhân hoặc endpoint suy đoán.
- Mật khẩu nguồn chỉ nhập lúc cần qua prompt/biến môi trường của tiến trình, không ghi tài liệu, mã, log hay manifest. Không có thông tin bí mật cần chép vào handover.
- Xác minh riêng quyền phân phối Bible text offline, tìm kiếm và trích dẫn; quyền text không tự bao gồm audio/TTS. Giấy phép Lucide không cấp quyền Bible text.
- Chưa xác định license cho mã/tài liệu của dự án và font đóng gói Android. Không xuất bản corpus hoặc release trước khi quyền tương ứng được xác nhận.

## 8. Lệnh hiện có và giới hạn môi trường

Lệnh native đã chạy, điều kiện môi trường và evidence nằm tại [báo cáo foundation](../06-quality/android-foundation.md). Với SDK 36 đã cấu hình và JDK tương thích Gradle 9.1, dùng wrapper `gradlew.bat :core:test :app:assembleDebug :app:lintDebug :app:assembleDebugAndroidTest`; test thiết bị cần emulator được chọn rõ và runner riêng. Chỉ build debug; `preReleaseBuild` cố ý chặn vì chưa có gói nội dung được duyệt/cấp quyền.

Các lệnh prototype dưới đây được giữ để tái lập nguồn cũ; không chạy lại trong phase foundation này. Đọc script trước khi chạy vì chúng ghi đè tệp sinh/báo cáo.

```text
python scripts/build_prototype.py
python -m http.server 8765 --bind 127.0.0.1 --directory design
node scripts/verify_prototype.cjs
node scripts/verify_prototype_failures.cjs
node scripts/export_prototype_screens.cjs
python scripts/export_mockup_overview.py
```

`prototype.html` có thể mở trực tiếp trên trình duyệt; máy chủ trên chỉ là preview cục bộ. Build web cần đường dẫn icon/runtime hiện có trong script. Test web cần Node/Playwright/Chrome ở đường dẫn hiện tại; exporter tổng quan cần Pillow và font Windows. Giới hạn portability của web không phải dependency native; chưa có release signing hoặc CI đã xác minh.

Đường dẫn cá nhân trong công cụ web cũ chưa được chuẩn hóa; native wrapper, SDK path cục bộ và scripts Android không yêu cầu phiên Codex/Figma. SDK/tool caches không nằm trong bộ tài liệu nguồn. Audit stdlib có lệnh riêng trong [hồ sơ audit](../audits/2026-10-25/capture_audit.py), tách với build ứng dụng và không cấp phép chạy lại Figma.

## 9. Hàng đợi quyết định kỹ thuật

Mỗi quyết định cần ghi phương án, bằng chứng/đo đạc, ảnh hưởng yêu cầu và test, người quyết định và ngày hiệu lực theo [quản lý thay đổi](../00-governance/change-control.md). Chỉ tạo ADR có quyết định thực tế; không viết một ADR “accepted” cho công nghệ chưa chọn.

| Chủ đề | Điều cần chốt trước triển khai liên quan | Trạng thái |
|---|---|---|
| Framework và UI Android | Kotlin/Compose cho foundation, module core/app, toolchain pin | Accepted engineering [ADR-001](../decisions/ADR-001-native-android-foundation.md); không phải quyết định PO lịch sử |
| Min/target OS và thiết bị chuẩn | Min 26, compile/target 36; đã test emulator API 35 | ADR-001 cho foundation; ma trận máy/OS thực và yêu cầu kho tại lúc phát hành còn mở |
| Lưu cá nhân và migration | AtomicFile/schema 1, giao dịch ghi lỗi, state tách edition | Accepted [ADR-002](../decisions/ADR-002-local-personal-state.md); migration/nâng cấp corpus và nghiệm thu vòng đời đầy đủ còn mở |
| Gói nội dung phát hành | Schema, manifest, định danh, phiên bản, kiểm tra toàn vẹn và kích hoạt/phục hồi | Chờ quyết định, phụ thuộc nội dung được duyệt |
| Corpus full phát triển | Tất cả 66 sách/1.189 chương từ PDF trích xuất; khoảng nhãn, source gaps, source map/QA | Accepted engineering [ADR-004](../decisions/ADR-004-full-pdf-content.md) theo chỉ đạo PO dùng dữ liệu đầy đủ; chưa duyệt chính văn hoặc quyền phát hành |
| Chỉ mục và alias tìm kiếm | Tìm không dấu/địa chỉ, danh mục alias đầy đủ, bộ truy vấn đo trên corpus được duyệt | Chờ quyết định |
| Backup Android | Không cloud/D2D backup state, lưu trong noBackupFilesDir; không hứa phục hồi sau gỡ/đổi máy | Accepted ADR-002; kiểm chứng thực tế trên ma trận OS/thiết bị còn mở |
| Dịch vụ góp ý | Người nhận/endpoint, vận chuyển, timeout/lỗi, retry/chống gửi lặp, retention và phản hồi | Chờ quyết định |
| Build/repository identity | Debug ID giữ `vn.ngoiloibible.app.sample` để tương thích cài đè bản phát triển; version `0.4.0-full`/code 4, wrapper và locks đã có | ADR-001/004; suffix ID không còn mô tả kích thước corpus; identity release/signing/CI/tài khoản kho còn mở; chưa có Git metadata |

Baseline yêu cầu final không phải approval mọi lựa chọn kỹ thuật. ADR-001–004 ghi lựa chọn triển khai thực tế trong phạm vi coding đã giao; các mục chờ quyết định vẫn giữ nguyên. Tích hợp corpus full không vượt điều kiện giấy phép/hiệu đính hay biến R2 thành đã nghiệm thu.

## 10. Kiểm chứng và bàn giao

[Đặc tả kiểm chứng](../06-quality/verification.md) quản lý test/coverage. [Native summary](../../reports/android/native-summary.json) ghi kết quả cho đúng APK/source/data hashes; [báo cáo phase](../06-quality/android-foundation.md) ghi phiên bản và giới hạn nghiệm thu. Kết quả build sample không chứng minh bản full đã qua kiểm thử. Browser report lịch sử vẫn lưu HTML SHA-256 `c8a2240f70c77e93929faa6b3452b10f8e79e6c796a71030a91dc513a985299c`, chưa đủ test-script/runtime hashes. Không nâng PASS của component/đóng gói thành toàn bộ requirement native đã đạt.

Agent tiếp theo đọc [handover](../00-governance/agent-handover.md), kiểm tra Git/thay đổi người dùng, chọn công việc từ backlog, chốt quyết định ảnh hưởng đến công việc rồi mới chỉnh mã. Cùng thay đổi mã phải cập nhật yêu cầu/UX/ADR/test/migration/release khi bị tác động; không giữ nhiều đặc tả cạnh tranh.

## 11. Delta UI và hiệu đính0.3.0

D-18 được triển khai trong ui/ReaderScreen,Sheets,Screens,BibleApp và ViewModel. SearchHighlight ánh xạ vị trí chuẩn hóa về UTF16 của nguyên văn để thêm AnnotatedString style vàng/đậm, không sửa nội dung. Core randomVerse loại đơn vị footer vừa trước; tab entry kích hoạt chọn, recomposition không kích hoạt. Content overlay theo ADR-005 được kiểm nguồn trước khi tạo asset; edition/reference giữ nguyên, contentRevision riêng.

Giải pháp Góp ý ở [proposal](../07-feedback/feedback-service-proposal.md) là Proposed, chưa phải dịch vụ/ADR accepted; không thêm quyền Internet hay gửi ra ngoài trong APK hiện hành.

## 12. Kênh Góp ý0.4 — chưa kích hoạt

D-19/ADR-006 chọn chuẩn bị Apps Script để gửi tới hộp thư cố định, không cần D1/dashboard. Core FeedbackSession giữ requestId khi retry cùng payload, đổi draft tạo ID mới. FeedbackHttpGateway chỉ nhận endpointHTTPSGoogleexec, kiểm đúng receiptId/requestId, giới hạn response16KiB và theo redirect chỉ sang script.googleusercontent.com. ViewModel gửi trên IO, chặn double submit, UI giữ draft khi lỗi/clear sau nhận receipt; form đã duyệt giữ nguyên các trường.

Apps Script validate payload, recipient cố định server, MailApp sender quyền chủ tài khoản, cap20/ngày và hash/receipt TTL24h. Không lưu message/email vào properties/log, chỉ mail là đích nội dung. Quyền INTERNET được thêm cho thao tác Góp ý; assets đọc vẫn offline. EndpointBuildConfig mặc định trống; chưa có OAuth/Google deployment/send thật. Source và hướng dẫn tại [backend](../../backend/feedback-apps-script/README.md), evidence mock tại [report](../../reports/feedback/backend-tests.json).

D-24 thêm readingHintDismissed optional boolean vào schema1 theo ADR-002, mặc địnhfalse cho file cũ. State publish sau AtomicFile commit; bookmark transaction đặt true cùng lần ghi. Gateway bắt phản hồi không JSON thành lỗi kênh chưa sẵn sàng, giữ draft/UUID; không hạ điều kiện receipt. Email required đồng bộ UI/core/Apps Script.

## D-27 — Contact-only29/10/2026

Luồng SubmitFeedback và state/draft đã bỏ khỏi mainUI/ViewModel; không còn buildconfig endpoint/INTERNET. FeedbackGateway cũ chuyển sang androidTest, core models/backend giữ làm lịch sử không nốiapp. ADR-009 ghi quyết định; release-preparation chỉ kiểm debug, không chứng nhận AAB. [Hồ sơ](../releases/1.0.0/README.md).

## D-28 — Content package theo build variant

[ADR-010](../decisions/ADR-010-release-content-packaging.md) thay giới hạndebug-only. Assets release sinh từ canonicaloutput; loader dùng ContentPackageContract và BuildConfig.BUILD_TYPE. Publication approval không đồng nhất với buildvariant hoặc release_ready. Xem [kiểm chứng](../06-quality/release-content-packaging.md); hash/edition/chínhvăn giữ nguyên.
