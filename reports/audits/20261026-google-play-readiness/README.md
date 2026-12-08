# Google Play Policy & Release Readiness Audit

**Ngôi lời: Bible Kinh Thánh — 26/10/2026, Asia/Bangkok**  
Trạng thái: **chưa sẵn sàng gửi xét duyệt**. Đây là báo cáo kiểm tra, không thay baseline NL-REQ-1.1 hoặc phê duyệt phát hành.

## 1. Kết luận và phạm vi

Có **3 Blocker, 4 High, 5 Medium, 1 Low và 5 Not Verified** trong danh sách 18 phát hiện bên dưới. Not Verified là trạng thái thiếu bằng chứng, không đồng nghĩa rủi ro thấp; một số mục sẽ chặn phát hành nếu chưa hoàn tất.

Các điểm tốt đã kiểm chứng: compile/target API36; quyền ứng dụng gọn; đọc/tìm/lưu cục bộ; gửi góp ý theo thao tác chủ động, HTTPS và kiểm receipt; cấu hình chống backup; dependency có lock; APK hiện tại có căn chỉnh native 16KB phù hợp qua kiểm tra tĩnh. Những điểm này không chứng minh AAB release đã đạt.

Ba trở ngại trực tiếp: chưa có bằng chứng quyền phân phối bản dịch; chưa có đường build/content release hoạt động; chưa có Privacy Policy đầy đủ công khai. Tiếp theo là Data safety, vận hành dữ liệu góp ý, kiểm thử release và độ tin cậy kênh góp ý.

### Bằng chứng và giới hạn

- Đọc điểm vào SSOT và handover; rà soát cấu hình Gradle, manifest, main Kotlin/Compose/domain/data/backend, resources, test source, lockfiles và tài liệu hiện hành. [Inventory và bằng chứng máy đọc](evidence.json), [danh sách phát hiện CSV](findings.csv) ghi 102 file được kiểm kê/hash và danh sách dependency. Việc đọc/parse máy không thay thế review thủ công từng câu Kinh Thánh hoặc kiểm chứng mọi nhánh thực thi.
- Xác minh **66/66 file** trong `build.json/source_sha256` vẫn khớp source hiện tại. Kiểm SHA APK, manifest đã merge bằng aapt, ZIP/native ELF bằng đọc nhị phân và `zipalign -c -P 16 -v 4`.
- Artifact kiểm tra: `artifacts/android/0.1.0-dev/20261026-search-feedback-light-02/Ngôi lời Bible Kinh Thánh.apk`; SHA256 `e53003ee069c5693953b662997957346ee7a48ef457eae89fe581e73e7ecc63a`.
- Đọc [build report](../../builds/20261026-search-feedback-light-02/build.json), [instrumentation](../../builds/20261026-search-feedback-light-02/instrumentation.json), lint XML, backend report và kiểm tra trực quan screenshot reader/settings. Kết quả cũ: 36 Android PASS trên API35 emulator/airplane; 59 JVM cached PASS; 13 backend mock PASS; lint 0 error/9 warning. **Không chạy lại build/test trong audit này.**
- Chủ sản phẩm xác nhận trong hội thoại đã nhận email góp ý. Ghi nhận là xác nhận của PO, không tiếp tục coi gửi email là hỏng. Chưa độc lập truy cập Inbox, deployed script/version/properties hoặc đo vận hành. Không gửi thư thử.
- Figma live/Play Console/tài khoản/production signing không được truy cập; chỉ dùng handoff, mockup/tokens/source/screenshot hiện có. Không xem HTML/Figma như bằng chứng native release.
- `git status --short --branch` thất bại: workspace không có Git metadata truy cập được. Branch/commit/working-tree status **unavailable**; không kết luận working tree sạch.
- Không mở lại PDF bằng mật khẩu, không hiệu đính 31.082 đơn vị, không chứng nhận license, không pentest/CVE certification hoặc bắt lưu lượng mạng thực tế.
- Chỉ tạo báo cáo mới trong thư mục audit này. Không sửa code/dependency/config/tài liệu baseline, không build mới, xóa dữ liệu, commit, gửi mail, upload hoặc publish.

## 2. Nguồn chính sách chính thức

Các trang sau được truy cập ngày 26/10/2026; cần kiểm lại vào ngày upload thực tế. Không dùng blog bên thứ ba để xác định yêu cầu.

| Mã | Nguồn chính thức và điểm áp dụng |
|---|---|
| P01 | [Target API](https://support.google.com/googleplay/android-developer/answer/11926878): từ 31/08/2026 app mobile mới/update phải target API36 trở lên. |
| P02 | [Android App Bundle](https://developer.android.com/guide/app-bundle), [ký ứng dụng](https://developer.android.com/studio/publish/app-signing): app mới dùng AAB và Play App Signing; debug APK hiện tại không phải gói upload phát hành. |
| P03 | [User Data](https://support.google.com/googleplay/android-developer/answer/10144311): yêu cầu minh bạch dữ liệu, Privacy Policy công khai và trong app, retention/deletion; account deletion áp dụng khi app tạo tài khoản. |
| P04 | [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469): khai báo đúng luồng dữ liệu, SDK, mục đích và bảo vệ dữ liệu. |
| P05 | [Intellectual Property](https://support.google.com/googleplay/android-developer/answer/9888072): cần quyền hợp lệ với nội dung và tài nguyên sử dụng/phân phối. |
| P06 | [Functionality, Content, UX](https://support.google.com/googleplay/android-developer/answer/9898783): chức năng ổn định, có ích; [core quality](https://developer.android.com/docs/quality-guidelines/core-app-quality) và [adaptive quality](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality) là hướng dẫn kiểm chất lượng. |
| P07 | [16KB](https://developer.android.com/guide/practices/page-sizes): kiểm cả thư viện native gián tiếp, alignment và runtime. Trang hiện hành nêu mốc 01/02/2027 chặn update không hỗ trợ; không mặc định dùng hạn cũ 2025 cho mọi trường hợp. |
| P08 | [Testing tài khoản cá nhân mới](https://support.google.com/googleplay/android-developer/answer/14151465): tài khoản tạo sau 13/11/2023 cần closed test tối thiểu 12 người opted-in liên tục 14 ngày và xin production access. |
| P09 | [App content/review](https://support.google.com/googleplay/android-developer/answer/9859455), [target audience](https://support.google.com/googleplay/android-developer/answer/9867159), [content rating](https://support.google.com/googleplay/android-developer/answer/9859655), [Families](https://support.google.com/googleplay/android-developer/answer/9893335). |
| P10 | [Metadata](https://support.google.com/googleplay/android-developer/answer/9898842), [preview assets](https://support.google.com/googleplay/android-developer/answer/9866151): nội dung listing trung thực, tên tối đa30ký tự, asset đúng chuẩn. |
| P11 | [Sensitive permissions/APIs](https://support.google.com/googleplay/android-developer/answer/16558241), [SDK safety](https://developer.android.com/guide/practices/sdk-best-practices). |
| P12 | [Policy deadlines](https://support.google.com/googleplay/android-developer/table/12921780?hl=en): gồm đăng ký app/package theo Android developer verification với mốc30/09/2026; cần xem trạng thái tài khoản thực tế. [Xác minh thiết bị tài khoản cá nhân mới](https://support.google.com/googleplay/android-developer/answer/14316361). |
| P13 | [Inappropriate Content](https://support.google.com/googleplay/android-developer/answer/9878810), [UGC](https://support.google.com/googleplay/android-developer/answer/9876937): đánh giá theo nội dung/hành vi, không tự kết luận vi phạm chỉ vì nội dung tôn giáo. |
| P14 | [Health declaration](https://support.google.com/googleplay/android-developer/answer/14738291), [Financial features declaration](https://support.google.com/googleplay/android-developer/answer/13849271): hoàn tất theo chức năng thực tế dù không có health/financial features. |

## 3. Danh sách phát hiện

Mức độ: **Blocker** = hiện chưa thể tạo/gửi gói phù hợp hoặc thiếu điều kiện trọng yếu; **High** = cần giải quyết trước upload để giảm rủi ro lớn; **Medium/Low** = cần xử lý/đánh giá theo tác động; **Not Verified** = bằng chứng ngoài phạm vi hoặc chưa có. Đây không phải quyết định vi phạm của Google.

### GP-01 — Blocker — Quyền nội dung và danh tính bản dịch chưa xác minh

- **Loại:** quyền nội dung; cần PO/chủ thể quyền xác nhận.
- **Bằng chứng:** `app/src/debug/assets/bible_content.manifest.json`: `content_status=full_corpus_unreviewed`, `release_ready=false`, debug-only. `docs/04-architecture/content-preparation.md:144–145` ghi chưa xác minh đủ ấn bản/bản dịch/người duyệt và chưa có bằng chứng quyền đóng gói/offline/tìm kiếm/trích dẫn. Sở hữu PDF không chứng minh quyền tái phân phối bản dịch.
- **Policy/rủi ro:** P05; có thể bị từ chối hoặc yêu cầu chứng minh quyền, kể cả phát hành miễn phí.
- **Khắc phục/đóng:** xác định tên ấn bản, đơn vị dịch/xuất bản/chủ thể quyền; lưu văn bản cấp phép hoặc căn cứ public-domain đúng lãnh thổ. Phạm vi phải bao gồm phát hành text trong app/offline, xử lý định dạng và đoạn trích trong screenshot/listing. Chốt attribution theo license, không tự phục hồi trang nguồn trái UX đã duyệt. PO duyệt chính xác gói/checksum và phạm vi phát hành.

### GP-02 — Blocker — Chưa có gói AAB release có nội dung và chữ ký hợp lệ

- **Loại:** kỹ thuật/release engineering.
- **Bằng chứng:** `app/build.gradle.kts:77–78` đặt lỗi vô điều kiện tại `preReleaseBuild`; corpus chỉ trong `app/src/debug/assets`, không có `app/src/release`. `BibleContentLoader.kt:18–23` yêu cầu `release_ready=false` và `full_corpus_unreviewed`. Không thể chỉ đổi cờ manifest thành true: loader sẽ từ chối. Không có AAB trong artifacts; release không có signingConfig được cấu hình trong file đã kiểm. APK đã giao là `.sample`, `debuggable=true`, có PreviewActivity/debug tooling trong merged manifest.
- **Policy/rủi ro:** P02/P06. Bỏ guard đơn thuần sẽ chưa tạo ra app release đọc được; upload debug APK cũng không đáp ứng đường phát hành app mới.
- **Khắc phục/đóng:** sau GP-01 và duyệt nội dung, thiết kế hợp đồng loader/package release có checksum/status hợp lệ, tích hợp content đúng source set, cấu hình upload signing ngoài repo và Play App Signing. Chốt package production, tạo AAB release không debuggable; kiểm APK sinh từ bundle, R8, manifest, content và chữ ký. Không dùng debug key cho bản upload. Chưa thực hiện sửa nào trong audit.

### GP-03 — Blocker — Privacy Policy hiện chưa đầy đủ và chưa có URL công khai được xác minh

- **Loại:** khoảng trống yêu cầu policy trước submission.
- **Bằng chứng:** `ui/BibleApp.kt:116–120` chỉ có sheet “Dữ liệu của bạn” ba đoạn; `ui/Screens.kt:165` liên kết sheet này. Chưa có định danh bên chịu trách nhiệm đầy đủ, retention/deletion email hoặc link policy công khai trong app. Không tìm thấy trang Privacy Policy hoàn chỉnh trong tài liệu hiện hành được rà soát. Không truy cập Console để xác nhận URL đã điền.
- **Policy/rủi ro:** P03; sheet hiện tại là thông tin hữu ích nhưng chưa đủ làm policy hoàn chỉnh. Trạng thái submission chưa sẵn sàng.
- **Khắc phục/đóng:** xuất bản policy HTML công khai, truy cập không đăng nhập/không chặn địa lý, không dùng PDF; nhận diện đúng app/chủ thể, contact privacy, dữ liệu/mục đích/Google processing, bảo mật, retention/deletion. Bổ sung link hoặc toàn văn đầy đủ trong app và điền URL Console. Đối chiếu lại Data safety và hành vi thực tế.

### GP-04 — High — Chưa có bộ khai báo Data safety khớp gửi góp ý

- **Loại:** hồ sơ compliance; tình trạng form trong Console chưa xác minh.
- **Bằng chứng:** `FeedbackGateway.kt:16–18` POST `requestId/category/message/email`; `Code.gs` gửi email tới mailbox PO và lưu receipt/hash; email là bắt buộc cho form. Product spec có luồng đọc local, nhưng gửi góp ý tạo luồng ngoài thiết bị. Không thể dùng “offline” để khai “không thu thập dữ liệu”.
- **Policy/rủi ro:** P04; khai thiếu email/nội dung góp ý hoặc khai không có collection có thể lệch hành vi thực tế.
- **Khắc phục/đóng:** lập bảng dữ liệu và mục đích được PO chốt; chuẩn bị câu trả lời và đối chiếu lại trên AAB. Bảng ở mục4 là dự thảo, không phải form đã nộp. Kiểm cả SDK và xử lý Google trước khi chốt sharing/encryption.

### GP-05 — High — Chưa chốt retention và quy trình xóa góp ý ở mailbox

- **Loại:** quyết định vận hành/quyền riêng tư.
- **Bằng chứng:** `Code.gs:4` TTL24giờ chỉ dành cho receipt; cleanup chạy khi có request mới. `backend/feedback-apps-script/README.md:49` nói mail giữ theo chính sách người vận hành còn phải chọn. `BibleViewModel.kt` ClearPersonalData chỉ xóa position/bookmarks/history local; không gọi backend xóa email. Nội dung/email trong form còn dùng `rememberSaveable` (`BibleApp.kt:40–42`).
- **Policy/rủi ro:** P03/P04; người dùng có thể hiểu sai nút xóa local; retention24giờ không áp dụng cho thư trong Gmail hay mọi log của Google.
- **Khắc phục/đóng:** PO quyết định thời hạn giữ email, ai có quyền truy cập, cách yêu cầu xóa và xử lý bản sao/trash theo khả năng thực tế. Công bố rõ phạm vi nút xóa local; xem xét bản soạn góp ý và reset settings khi dùng nhãn “dữ liệu cá nhân”. Không cần triển khai xóa tài khoản vì app hiện không tạo tài khoản, nhưng vẫn phải có chính sách xử lý dữ liệu đã gửi.

### GP-06 — High — Chưa có nghiệm thu release trên ma trận thiết bị phù hợp

- **Loại:** quality/verification gap, chưa phải chứng minh app đang lỗi.
- **Bằng chứng:** build/instrumentation run02 kiểm **debug trên API35 emulator**. Report nói chưa chứng nhận TalkBack/font200%/full performance/process-death/migration; NFR-01–05 trong product spec vẫn là mục tiêu. Không có AAB/release test, Android16/API36 runtime hoặc minAPI26 trong evidence hiện hành.
- **Policy/rủi ro:** P06; crash/ANR, UI che nút và mất dữ liệu chỉ có thể xuất hiện trên release/R8/OS hoặc thiết bị khác. Không lấy 36PASS thành nghiệm thu toàn MVP.
- **Khắc phục/đóng:** kiểm clean install offline; đọc xuyên66sách, search/bookmarks/3history/IME, Aa, font200%/TalkBack, small screen/landscape/tablet, API26/35/36 và Android public mới nhất tại thời điểm phát hành; thiết bị thật, process death/update, dữ liệu lỗi/thấp bộ nhớ, mạng lỗi/retry. Đo các ngưỡng p95 đã chốt và 1.000bookmark. Chạy Play pre-launch report, xử lý lỗi trọng yếu; mọi evidence gắn build/source/content/hash.

### GP-07 — High — Kênh góp ý công khai có hạn mức toàn cục nhỏ và dễ bị chiếm quota

- **Loại:** kỹ thuật/vận hành; không có bằng chứng vi phạm policy trực tiếp.
- **Bằng chứng:** `Code.gs:3` DAILY_SEND_LIMIT20 cho toàn dịch vụ; UUID do client tự tạo, endpoint công khai, kiểm payload và global lock nhưng không có xác thực client/hạn mức theo nguồn. Người ngoài biết URL có thể tạo request hợp lệ tiêu thụ20lượt. URL trong app là endpoint công khai, không phải credential cần giấu.
- **Policy/rủi ro:** P06/P03; user thật gặp LIMIT, mailbox nhận spam hoặc không còn kênh hỗ trợ. Receipt chống trùng không phải chống abuse. PO đã xác nhận nhận email, nên đây là rủi ro vận hành, không phải lỗi “không gửi được” còn mở.
- **Khắc phục/đóng:** chốt lưu lượng dự kiến và ngưỡng chấp nhận; thử hạn mức/bận/lỗi/retry, cách giám sát không ghi nội dung nhạy cảm, đầu mối hỗ trợ và phương án tạm ngưng/khôi phục. Nếu cần backend có rate limiting/abuse control, lập ADR/change riêng. Không đặt secret tĩnh trong APK để coi là chống abuse.

### GP-08 — Medium — Corpus chưa hiệu đính/duyệt và còn ngoại lệ nguồn

- **Loại:** chất lượng nội dung; tách khỏi quyền ở GP-01.
- **Bằng chứng:** manifest có66sách/1189chương/31082đơn vị,4dải ghép/15nhãn vắng; limitations giữ chữ Hàn/inline notes và không chứng nhận proofreading. `content-preparation.md:164` có2618section/1715dòngheading/555spacingoverlay, không phải review nghĩa toàn bộ.
- **Policy/rủi ro:** P06/P10; nguồn cơ học đủ không chứng minh đúng chính văn; listing “bản dịch chuẩn/đã hiệu đính” chưa có căn cứ. Không tự coi15nhãn vắng là15lỗi phải điền.
- **Khắc phục/đóng:** PO chỉ định người duyệt nội dung, danh sách ngoại lệ và tiêu chuẩn chấp nhận; review toàn corpus theo yêu cầu NFR-03, ưu tiên ranh giới câu/ghi chú/spacing. Duyệt package/checksum, giữ source map/corrections; không lấy bản khác tự điền.

### GP-09 — Medium — Copy còn trạng thái nội bộ và mô tả mục đích cần PO duyệt cho public

- **Loại:** UX/metadata/editorial review; không tự kết luận vi phạm tôn giáo.
- **Bằng chứng:** `BibleApp.kt:158` luôn “Bản nội bộ”; `BibleApp.kt:124` có “Bản phát triển…” và thông điệp bội đạo/hủy diệt theo PO đã chốt. Reader/settings screenshot khớp nhãn nội bộ. Nội dung này không chứng minh hate speech; chưa có review toàn corpus theo P13.
- **Policy/rủi ro:** P10/P13/P06; public listing dễ lệch với app thử nghiệm, mục đích đọc Kinh Thánh chưa được diễn đạt nhất quán; tuổi mục tiêu/content rating cần căn cứ nội dung thực.
- **Khắc phục/đóng:** PO duyệt copy public và phạm vi thông điệp; quyết định có hiển thị edition/copyright theo giấy phép. Đánh giá ngữ cảnh tôn giáo/lịch sử, bạo lực/tình dục trong toàn corpus khi điền IARC; không tự xóa/chỉnh chính văn hoặc copy PO trong audit.

### GP-10 — Medium — Tài liệu bàn giao còn thông tin đã cũ/mâu thuẫn trạng thái

- **Loại:** governance/reproducibility.
- **Bằng chứng:** `docs/README.md` và handover có cả các đoạn build cũ, alias chưa duyệt, góp ý chờ deployment; `latest-apk.md` vẫn nói GET missingdoGet và chưa có live delivery. PO vừa xác nhận mail đã nhận. `design/README.md` có đoạn “chưa có build Android” trong khi run02 tồn tại. Một số đoạn có nhãn lịch sử, nhưng các đoạn khác chưa được phân biệt nhất quán.
- **Policy/rủi ro:** không phải policy violation trực tiếp; có thể dẫn agent điền sai App content hoặc build nhầm.
- **Khắc phục/đóng:** sau audit được xem xét, cập nhật current-state một điểm, giữ lịch sử có ngày/runID; ghi xác nhận mail của PO đúng mức bằng chứng. Chốt release checklist/handover, chạy docs validator khi sửa. Không sửa baseline ở đợt audit này.

### GP-11 — Medium — Chưa có hồ sơ kiểm điều kiện license của dependencies/assets

- **Loại:** license distribution evidence gap.
- **Bằng chứng:** `app/build.gradle.kts:54` loại `/META-INF/{AL2.0,LGPL2.1}`; APK chỉ thấy một số LICENSE.txt. Lockfile có nhiều thư viện AndroidX/Kotlin và transitive; không có danh mục notice/obligation hoàn chỉnh được xác minh. `design/app-icon/icon.svg` có tài nguyên sinh cục bộ, nhưng không có biên bản duyệt toàn bộ quyền asset/font/store listing.
- **Policy/rủi ro:** P05; không kết luận cứ bỏ META-INF là vi phạm — phải kiểm điều kiện thật của từng gói/asset.
- **Khắc phục/đóng:** lập inventory release dependencies kèm license/notice, kiểm obligation của file phân phối; giữ/phân phối notice ở vị trí phù hợp. Kiểm quyền icon/font/hình và screenshot chứa nội dung có bản quyền. Không tự nâng dependency hay khôi phục notice thiếu căn cứ.

### GP-12 — Medium — Khả năng co giãn layout chưa được xác minh, lint có cảnh báo liên quan

- **Loại:** UX/compatibility.
- **Bằng chứng:** `Sheets.kt:50,140` dùng screenHeightDp/screenWidthDp; lint `ConfigurationScreenWidthHeight`2cảnh báo. Nút48dp, semantic labels, fontScale grid đã có trong code, nhưng chưa có test font200%/TalkBack/multiwindow. Chưa có bằng chứng clipping cụ thể trên các môi trường đó.
- **Policy/rủi ro:** P06, đặc biệt modal/keyboard/narrow window. Hướng dẫn chất lượng không đồng nghĩa mọi lint warning là vi phạm bắt buộc.
- **Khắc phục/đóng:** kiểm cửa sổ thực/IME/landscape/resize, largefont và thứ tự focus; sửa layout nếu test chỉ ra lỗi. Ghi thiết bị/OS/case thay vì tuyên bố đạt từ screenshot đơn lẻ.

### GP-13 — Low — Launcher chưa có monochrome icon, vector dài

- **Loại:** polish/performance recommendation.
- **Bằng chứng:** lint có2MonochromeLauncherIcon và1VectorPath; vector5672ký tự; icon adaptive đã đóng gói. `design/app-icon/preview.png` là540×540, không phải asset store512×512 đã duyệt.
- **Policy/rủi ro:** P06/P10; trải nghiệm themed icon chưa hoàn thiện. Không có căn cứ nói monochrome là blocker upload hiện tại.
- **Khắc phục/đóng:** cân nhắc monochrome và tối ưu vector; xuất asset store đúng chuẩn theo GP-17 rồi test launcher/themed icon. Không thay asset trong audit.

### GP-14 — Not Verified — Tài khoản, xác minh và điều kiện production access

- **Loại:** chỉ xác minh trong Console; có thể là blocker.
- **Bằng chứng:** không có quyền truy cập Console hoặc bằng chứng loại/ngày tạo tài khoản, verification/package registration, closed test hay production access.
- **Policy/rủi ro:** P08/P12; nếu là tài khoản cá nhân mới, emulator tests không thay12testers/14ngày closed test. Mốc registration30/09/2026 đã qua, cần xác minh trạng thái thực tế, không suy app mới đã đăng ký tự động.
- **Khắc phục/đóng:** PO cung cấp/xác nhận account type/date, identity/contact/device verification và Android developer verification; xem Dashboard production access/testing requirements. Chạy closed test có phản hồi thật nếu áp dụng, xin production access sau khi đủ điều kiện. Không mua/hợp thức hóa tester giả.

### GP-15 — Not Verified — App content, tuổi mục tiêu và phân loại nội dung

- **Loại:** Console + PO; mandatory forms chưa có bằng chứng.
- **Bằng chứng:** product chỉ nói người Việt đọc cá nhân, chưa chốt nhóm tuổi/thị trường. Không có export/screenshot khai báo Ads, App access, Target audience, IARC, Health/Financial hoặc Data safety.
- **Policy/rủi ro:** P09/P13/P14; có nội dung tôn giáo không tự cho phép chọn “Everyone”; Families phụ thuộc nhóm tuổi và cách app được tiếp thị.
- **Khắc phục/đóng:** PO chốt tuổi/thị trường theo thực tế. Điền IARC dựa trên nội dung đầy đủ; khai Ads=No và unrestricted/no login nếu release vẫn khớp source. Health/Financial=no relevant features theo code hiện tại, vẫn hoàn thành form được yêu cầu. Nếu nhắm trẻ em, đánh giá Families và việc gửi email trẻ em trước phát hành; không chọn18+ chỉ để né policy.

### GP-16 — Not Verified — Bảo mật/SDK release và hành vi mạng thực tế

- **Loại:** verification gap; không có bằng chứng SDK độc hại hay CVE cụ thể.
- **Bằng chứng:** lockfile có103coordinate runtime debug (không phải103SDK độc lập), chủ yếu AndroidX/Kotlin/coroutines/Guava; không thấy Firebase/AdMob/Facebook/billing/analytics/crash SDK trong declarations/lockfile đã đọc. Lint3cảnh báo thư viện có phiên bản mới không chứng minh vulnerability. Không có `releaseRuntimeClasspath` trong lockfile. Chưa đo traffic SDK/OS, chưa kiểm cảnh báo Console/SDK Index cho bản release.
- **Policy/rủi ro:** P03/P11; dependency của release có thể khác debug, SDK gián tiếp vẫn thuộc trách nhiệm developer.
- **Khắc phục/đóng:** xuất dependency graph/SBOM release khi được phép build, kiểm SDK Index/Console và cảnh báo security theo phiên bản cụ thể; network observation app thực tế trước/sau gửi góp ý; kiểm components/exported và logs bản release. Giữ lock/checksum, không tự nâng toàn bộ chỉ vì có version mới.

### GP-17 — Not Verified — Store listing và định danh/chữ ký/version phát hành

- **Loại:** PO/Console/release assets; có thể chặn submission.
- **Bằng chứng:** production source `applicationId=vn.ngoiloibible.app`; debug `.sample`. Chưa có xác nhận quyền dùng/availability package, Play App Signing/upload key. Defaultversion code5/name0.1.0 có override qua Gradle; policy nội bộ dự kiến1.0.0/code1 nếu chưa dùng. Tên đã chốt **26ký tự**, dưới30. Chưa tìm được feature graphic1024×500 trong designPNG đã kiểm; không có bộ listing release được duyệt. Mockup cũ không đại diện release.
- **Policy/rủi ro:** P02/P10/P12; package/chữ ký sau upload gắn chặt vòng đời app, versionCode không được tái sử dụng. Chuyển từ `.sample` sang production là app riêng, không tự cập nhật hoặc mang bookmarks debug sang.
- **Khắc phục/đóng:** chốt package, appSigning/upload key ownership/backup, version chưa dùng trên Console. Google không bắt đầu ở versionName0.x hoặc1.0.0:1.0.0 là lựa chọn sản phẩm. Duyệt icon512×512PNG≤1024KB, feature1024×500, tối thiểu2screenshot phù hợp, short≤80/full≤4000, contact và policyURL. Mô tả đúng offline/search/bookmarks; không quảng bá voice/audio/AI chưa có.

### GP-18 — Not Verified — 16KB runtime và bundle-generated APK

- **Loại:** compatibility verification gap; kiểm tĩnh hiện tại đạt trong phạm vi nêu dưới.
- **Bằng chứng:** APK chứa `libandroidx.graphics.path.so` cho arm64-v8a/armeabi-v7a/x86/x86_64; lockfile `androidx.graphics:graphics-path:1.0.1`. Tất cả PT_LOAD có alignment16384, địa chỉ/offset phù hợp16KB; RELRO bao trọn LOAD riêng cộng padding, không có LOAD writable kế tiếp trong vùng làm tròn. `zipalign -c -P 16 -v 4` exit0/Verification successful. Chưa có AAB để kiểm PAGE_ALIGNMENT_16K, chưa chạy thiết bị/emulator16KB.
- **Policy/rủi ro:** P07. Không được kết luận “Kotlin nên không cần16KB”; static pass chưa thay runtime/Play-generated splits.
- **Khắc phục/đóng:** kiểm AAB config/bundletool và APKs sinh ra; chạy16KB64bit xác nhận bằng `adb shell getconf PAGE_SIZE`, smoke test đọc/search/Aa/góp ý. Không cần nâng native dependency nếu chưa có lỗi/cảnh báo cụ thể.

## 4. Luồng dữ liệu và dự thảo khai báo

Đây là đề xuất dựa trên code; chưa phải câu trả lời đã nộp hoặc phê duyệt trên Console.

| Dữ liệu/hành vi | Bằng chứng | Hướng khai báo/việc cần xác minh |
|---|---|---|
| Email do người gửi nhập | FeedbackPayload → HTTPS → Apps Script/MailApp → mailboxPO; bắt buộc trong form | Personal info / Email address, collected. Góp ý là tùy chọn đối với việc sử dụng app đọc, nên không tự đánh Required toàn app chỉ vì field bắt buộc. |
| Nội dung góp ý/category | Cùng payload, lưu trong thư | Dự kiến Other user-generated content; kiểm cách phân loại support message theo form và mục đích App functionality/Developer communications; chỉ thêm Analytics nếu thực tế phân tích như định nghĩa của Google. |
| UUID ngẫu nhiên theo request | FeedbackSession tạo UUID, receipt/hash trong Script properties | Correlation của lượt gửi, không phải device/ad ID ổn định theo code. Vẫn là metadata phải mô tả trong privacy/data map; không tự khai tracking device ID. |
| Dấu trang/vị trí/chữ/theme/history3mục | AtomicFile trong noBackupFilesDir; không đính kèm payload | Chỉ xử lý local theo source, không khai là collection off-device nếu release/network cũng xác nhận như vậy. |
| Feedback draft | rememberSaveable trong UI; không có persistent backend queue | Không cam kết lưu sau mọi lần processdeath, không mô tả là auto gửi nền. |
| Google processing/network metadata | Android HTTPS tới Apps Script và result hostGoogle; MailApp | Cần xác minh điều kiện service-provider/user-initiated sharing exception và cách Google xử lý/logging. Dùng Google không tự động đồng nghĩa phải chọn Shared=Yes, cũng không đủ cơ sở chọn No. Không suy có/không location hoặc IP retention. |

Google định nghĩa dữ liệu chỉ xử lý trên thiết bị nằm ngoài collection off-device; lựa chọn optional xét toàn chức năng app, và một số chuyển giao được miễn khai sharing. Việc lưu email lâu dài không phải ephemeral. [Hướng dẫn Data safety](https://support.google.com/googleplay/android-developer/answer/10787469).

HTTPS trong transport là bằng chứng mã hóa kết nối client; không phải end-to-end encryption hoặc chứng nhận toàn bộ lưu trữ/mail delivery. Chỉ đánh “all user data encrypted in transit” sau khi xác minh mọi luồng/SDK trong release.

## 5. Những điểm đã đạt trong phạm vi kiểm tra và policy chưa áp dụng trực tiếp

- **Target API:** source và merged debug manifest đều36, min26, khớp P01 hiện hành. Không cần tăng target chỉ để hoàn tất audit; runtime mới vẫn phải kiểm.
- **Permissions:** main manifest chỉINTERNET; merged APK thêm signature permission nội bộ `DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`. Không thấy camera/microphone/storage/location/contacts/notification/AD_ID/QUERY_ALL_PACKAGES/all-files/accessibility service/foreground service/exact alarm. ProfileInstallReceiver exported nhưng được bảo vệ `android.permission.DUMP`; không coi mọi exported component là lỗ hổng. LauncherMainActivity exported là bình thường. PreviewActivity/ComponentActivity trong debug phải kiểm lại đã vắng ở release.
- **Privacy nền tảng:** allowBackup=false, fullBackupContent=false; data extraction exclusions cloud/device transfer; AtomicFile nằm noBackupFilesDir. Không có chứng nhận backup trên mọiOEM. Không có account/signup; yêu cầu account deletion chưa kích hoạt bởi chức năng hiện tại. Xóa dữ liệu góp ý vẫn thuộc GP-05.
- **Feedback transport:** endpointHTTPS/domain allowlist, redirect chỉGoogle result host, timeout/response-size limit, receipt trùng request mới báo nhận; backend validation/lock/quota/fixed destination. Không tìm thấy credentials cần nhúng vào APK. OAuthsend_mail là scope tài khoản vận hành Apps Script, không phải quyền Gmail của người dùng Android.
- **Phạm vi:** không thấy ads/tracking, payment/donation/subscription, account/social/publicUGC, health/financial/gambling/AI-generation/voice/audio trong app hiện tại. Vì vậy chưa có căn cứ yêu cầu Billing, UGC moderation công khai, social child-safety flow, microphone hoặc notification permission. Feedback riêng gửi developer không phải nội dung cho người dùng khác xem. Thêm các chức năng đó phải audit lại.
- **Minimum functionality:** reader có search/navigation/bookmarks/settings offline, không chỉ là một trangPDF/tĩnh. Chưa có căn cứ kết luận vi phạm limited-functionality chỉ vì app đọc sách. Độ ổn định/utility của release vẫn chưa nghiệm thu.
- **Nội dung tôn giáo:** không tự bị cấm; phải đánh giá ngữ cảnh và khai rating trung thực. Chưa chứng minh hate speech hay nội dung bất hợp lệ qua đoạn About đã kiểm. Full-content review vẫn còn mở.
- **Deadline mới:** thay đổi contacts/location/calllog/FGS đến27/01/2027 không trực tiếp áp dụng với quyền/chức năng hiện có. Registration/account vẫn cần kiểm GP-14. Không đảm bảo future policy không thay đổi.

## 6. Câu hỏi cần chủ sản phẩm xác nhận

1. PDF là bản dịch/ấn bản nào, ai nắm quyền? Có văn bản cho phép phát hành text/offline và dùng trích đoạn để quảng bá không? Ai chịu trách nhiệm duyệt chính văn cuối?
2. Phát hành ở Việt Nam hay thêm quốc gia nào; nhóm tuổi thực sự nhắm tới? Có chủ đích phục vụ trẻ em không?
3. Tài khoản Play Console cá nhân hay tổ chức, tạo khi nào, đã verification/production access chưa? Có sẵn nhóm closed testers nếu áp dụng không?
4. Chủ thể/tên liên hệ trong Privacy Policy là ai; email liên hệ quyền riêng tư có dùng mailbox hiện tại không? Thời hạn giữ/xử lý/xóa email góp ý và người được đọc là gì?
5. Duyệt package production `vn.ngoiloibible.app`, kế hoạchversion1.0.0 và người sở hữu upload/app-signing keys? Có package/version nào đã upload trước đây không?
6. Có giữ copy About hiện tại cho public không; thay nhãn “Bản nội bộ” theo trạng thái release thế nào? Có kế hoạch quảng cáo/thu tiền trong bản đầu khác scope hiện hành không?

Không yêu cầu gửi mật khẩu, keystore private key, token hoặc toàn bộ mail cá nhân để trả lời các câu hỏi trên.

## 7. Checklist theo thứ tự thực hiện

Mọi dòng còn unchecked; audit không tự phê duyệt hoặc thực thi thay đổi.

### P0 — Trước khi chuẩn bị upload

- [ ] GP-01/08: xác minh edition/license/attribution, người duyệt, package/checksum và ngoại lệ nội dung được chấp nhận.
- [ ] GP-14/17: chốt account/package/thị trường, verification/registration, production-access conditions và người giữ key.
- [ ] GP-03/04/05: chốt data map, retention/deletion, Privacy Policy public và dự thảoData safety; đối chiếu với Google processing thực tế.
- [ ] GP-02: phê duyệt công việc release riêng, tích hợp content release và loader đúng hợp đồng, uploadsigning/PlayAppSigning; không chỉ bỏ guard.

### P1 — Trước closed/open test hoặc production submission tương ứng

- [ ] BuildAABrelease khi được phép; kiểm khôngdebuggable, endpoint, version/package, signature, merged manifest/permissions/components, dependency graph/SDK/license và assets/checksum.
- [ ] GP-06/12/18: test release sinh từAAB trên API26/35/36 và OS hiện hành, realdevice/16KB, offline/lifecycle/upgrade/performance/accessibility/windowlayout; gắn evidence đúngbuild.
- [ ] GP-07: nghiệm thu mail receipt/quota/retry/abuse/support/retention; lưu biên bản PO đã nhận mail, không dùng mock thaymail thật.
- [ ] GP-15: hoàn tất Appaccess, Ads, Targetaudience, IARC, Data safety, Health/Financial và các declarationConsole thực sự yêu cầu; review Families nếu áp dụng.
- [ ] GP-17: duyệt listing/assets/screenshotrelease/contact, đủ quyền sử dụng; không quảng bá chức năng chưa có.
- [ ] Closedtest đủ điều kiện nếu áp dụng; thu feedback, sửa lỗi, xin productionaccess; chạy/đánh giá prelaunchreport.

### P2 — Ngay trước Send for review

- [ ] Kiểm lại P01–P14 và deadline theo ngày upload; ConsolePolicyStatus không còn vấn đề chưa xử lý hoặc thiếuform.
- [ ] PolicyURL mở công khai, linktrongapp hoạt động; Data safety/Ads/age/rating khớp bundle được gửi.
- [ ] Uploadartifact/versioncode đúng; testtrack → production giữ cùngartifact nếu promote; có release notes/knownlimitations và kế hoạch monitor/rollback/update, không cam kết tái dùngversioncode.
- [ ] Sửa trạng tháicũ trongSSOT/handover, chạyvalidator sau thaydocs; baseline requirements và releaseapproval tách biệt. Ghi Gitcommit/branch thật khi cómetadata.
- [ ] PO duyệt candidate/bằng chứng/các rủi ro còn lại và cho phép thao tác gửi xét duyệt. Audit này chưa cấp phép publish.

## 8. Cách tiếp tục và tiêu chí đóng audit

Agent tiếp theo đọc báo cáo → evidence.json → docs/README.md → docs/00-governance/agent-handover.md → latest-apk và nguồn canonical. Giữ nguyên FR/US/AC và file lịch sử. Xin quyết định PO cho câu hỏi phụ thuộc; chỉ sửa sau khi có nhiệm vụ mới cho phép. Mỗi remediation nối GP-ID → change/ADR nếu cần → source → test → candidateAAB/release record. Không dùng nguồn chat thay cho hồ sơ quyền/kiểm thử.

Audit chỉ có thể chuyển sang ready-to-submit khi baBlocker đã đóng bằng bằng chứng, High đã xử lý/kiểm chứng, các điều kiện Console đã xác minh và PO duyệt candidate. Kết quả xét duyệt cuối cùng thuộcGoogle; việc đóng audit không bảo đảm được chấp thuận.
