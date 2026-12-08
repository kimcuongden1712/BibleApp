# Handover — Android nội bộ với dữ liệu PDF đầy đủ

**Hiện hành docs1.1.13 — D-29/CHG-015:** PO chốt giữ thư hỗ trợ tối đa12tháng, nhận yêu cầu xóa qua email, ngày hiệu lực/cập nhật29/10/2026. Local policy đã cập nhật; chưa xác minh website được xuất bản lại. [Chi tiết](../releases/1.0.0/privacy-policy-publication.md). Không có SLA30ngày được phê duyệt.

**Hiện hành29/10, docs1.1.12 — tiếp tục D-29/CHG-015:** URL Google Sites do PO cung cấp đã tích hợp vào source; [quan sát trang, kiểm chứng và việc còn mở](../releases/1.0.0/privacy-policy-publication.md). Policy công khai còn đoạn draft/retention chưa chốt; source mới chưa có device test hoặc AAB ký.

**Hiện hành D-29 / CHG-015 — 29/10/2026, docs1.1.11:** PO xác nhận đã hoàn tất xác minh tài khoản, listing và App content; tài khoản Personal. Đây là thông tin PO cung cấp, chưa kiểm tra Console. Chuẩn bị ký upload và kiểm build local; chưa upload/publish. Xem [hướng dẫn ký và trạng thái](../releases/1.0.0/upload-signing.md). Những trạng thái pending tài khoản bên dưới là lịch sử trước D-29.

**Hiện hành29/10 — docs1.1.10, D-28/CHG-014:** JSON/manifest cho release và loader theo variant đã chuẩn bị; [source/build/evidence](../06-quality/release-content-packaging.md). Giữ PDF/checksum/edition; không tự xác nhận quyền/duyệt/publish. Các trạng thái release bị chặn vô điều kiện bên dưới là lịch sử trướcD-28.

## Lịch sử trước D-28

**Hiện hành29/10/2026 — docs1.1.9, D-26/D-27/CHG-013:** chuẩn bị GooglePlay; Dev7Jobs/18+/ViệtNam; bỏ form/gửi góp ý trong app, chỉ hiển thị email. [Policy/listing/release và handover](../releases/1.0.0/README.md). Các trạng thái build/email bên dưới là lịch sử trước delta; D-27 đã build kiểm chứng debug36cases; latest-apk dẫn artifact mới, chưa phải AAB phát hành. Baseline NL-REQ-1.1 giữ; chưa duyệt public release/quyền.

## Lịch sử trước D-27

**Build hiện hành theo PO:** APK0.1.0-dev/code5 gồm D-23–D-25 đã build/lint và kiểm thử Android. [Artifact/evidence/bàn giao](../06-quality/latest-apk.md). Chỉ dẫn chưa build trước đó đã được thay bằng yêu cầu build mới; không gửi mail hoặc publish.

**Lịch sử trước build D-25/CHG-012:** đã sửa source màu sáng theo prototype; [mapping/evidence](../06-quality/light-palette.md). Các sửa D-23/D-24 cũng chưa nằm trong APK đã giao.

**Lịch sử trước build D-24/CHG-011:** email bắt buộc, helper có khung/icon/X; endpoint thực tế missing doGet, cần chủ tài khoản cập nhật deployment. [Evidence và bước tiếp theo](../06-quality/feedback-required-email.md). Không có thư thử hoặc APK mới.

**Lịch sử trước build D-23/CHG-010:** Mã66sách, lịch sử3mục và ranking cụm từ đang ở source. [Delta/evidence/bàn giao](../06-quality/search-enhancements.md). APK0.1.0-dev đã giao vẫn là bản trước delta này; không dùng test cũ chứng minh source mới.

**Hiện hành:** đã build APK **0.1.0-dev/code5** gồm D-20/D-22, có kiểm thử emulator. Xem [APK/evidence và bàn giao](../06-quality/latest-apk.md). PO đã cho phép build; lệnh chưa build trước đó được thay thế. Chưa publish Google Play.

## Lịch sử trước build — D-20 / CHG-007

Ngày26/10/2026: revision tài liệu **1.1.8**, baseline yêu cầu vẫn NL-REQ-1.1. [Hồ sơ thay đổi và kiểm chứng](../06-quality/pending-source-changes.md) là điểm vào cho delta mới. Tại revision trước, PO yêu cầu **chưa build APK mới**; không dùng kết quả0.4.0 để chứng minh source hiện tại đã chạy trên Android. Chưa cập nhật Figma/HTML hoặc phát hành. File gốc/snapshot được giữ.


Ngày **26/10/2026**. Baseline yêu cầu **NL-REQ-1.1**, revision tài liệu **1.1.8**. Yêu cầu final theo PO; Android hiện tại chưa nghiệm thu toàn MVP hoặc phát hành công khai.

## Sản phẩm và nguồn chuẩn

**Ngôi lời: Bible Kinh Thánh** phục vụ người Việt đọc và học cá nhân, ưu tiên offline, thao tác đơn giản và chữ dễ đọc. Bốn tab: Đọc, Tìm kiếm, Đã lưu, Cài đặt. MVP có chọn sách/chương/câu, tìm địa chỉ/từ khóa không dấu, đọc tiếp, dấu trang, chữ/theme, quản lý dữ liệu, Góp ý và footer câu ngẫu nhiên kèm địa chỉ. Không tài khoản/import PDF cho người đọc; voice/audio/thói quen/notes/highlight/export/share ngoài MVP.

Đọc [index](../README.md) → [sản phẩm](../01-product/product-specification.md) → [nghiên cứu/quyết định](../01-product/research-and-decisions.md) → [backlog/AC](../02-requirements/backlog.md) → [UX](../03-ux-ui/ux-specification.md). Sau đó đọc [kỹ thuật](../04-architecture/technical-specification.md), [nội dung](../04-architecture/content-preparation.md), [lộ trình](../05-delivery/platform-and-roadmap.md), [kiểm chứng](../06-quality/verification.md) và **[báo cáo Android](../06-quality/android-foundation.md)**. Không cần chat hoặc phiên Figma để tiếp tục.

FR/NFR/BR chỉ định nghĩa trong product spec; US/AC trong backlog. Không viết lại scope từ handover/lịch sử. Không phục hồi mục Nguồn Kinh Thánh trong Cài đặt hoặc dòng metadata đã bỏ trong hộp câu.

## Hiện trạng và entry points

| Vị trí | Vai trò |
|---|---|
| `core/src/main/kotlin/vn/ngoiloibible/core/` | Model, tham chiếu, điều hướng, tìm kiếm JVM. Câu ghép có endVerse; các nhãn trong dải mở cùng đơn vị nguồn |
| `app/src/main/java/vn/ngoiloibible/` | Activity, ViewModel, state/action và UI Compose bốn tab theo ADR-001 |
| `app/src/main/java/vn/ngoiloibible/data/` | BibleContentLoader kiểm checksum/status/counts; PersonalStateStore dùng AtomicFile/schema1 trong noBackupFilesDir theo ADR-002 |
| `app/src/debug/assets/` | Toàn bộ 66 sách/1.189 chương từ PDF; không đóng gói bốn chương mẫu. Bản phát triển theo ADR-004 |
| `output/bible/android-full/` | Runtime JSON/manifest, source-map và QA. 31.082 đơn vị văn bản, 31.086 nhãn số, bốn dải ghép, 15 nhãn vắng theo bản trích |
| `scripts/android/` | Chuẩn bị nội dung, Python tests, instrumentation trên emulator chỉ định và collector evidence |
| `gradlew.bat`, `gradlew`, `gradle/wrapper/`, Gradle configs/lockfiles | Build portable; SDK/cache/local.properties không thuộc source |
| `reports/android/` | Build/XML JVM/lint/Python/instrumentation hiện hành, source/APK hashes |
| `reports/history/` | Evidence sample trước tích hợp đầy đủ; giữ ZIP/manifest, không áp kết quả cũ lên gói mới |
| `design/` | HTML0.3, tokens, Figma gốc. HTML vẫn bốn chương mẫu, không phải runtime native |
| `output/bible/bb.*` | Raw/pages/structured/reports gốc bất biến; draft không phải ấn bản phát hành được duyệt |
| `docs/history/` | 88 file trước hợp nhất và snapshot35file docs1.0.0; không sửa để làm validator đạt |

Native dùng min SDK26, compile/target36, bytecode17, AGP9.0.1/Gradle9.1.0/Kotlin2.2.10. [ADR-001](../decisions/ADR-001-native-android-foundation.md), [ADR-002](../decisions/ADR-002-local-personal-state.md), [ADR-003](../decisions/ADR-003-debug-content-boundary.md), [ADR-004](../decisions/ADR-004-full-pdf-content.md) ghi lựa chọn triển khai theo nhiệm vụ coding, không phải xác nhận PO đã chọn từng thư viện từ trước.

Version nội bộ `0.4.0-full`; package giữ `vn.ngoiloibible.app.sample` từ foundation để không đổi định danh cài đặt phát triển. Edition đầy đủ `bb-full-81c0c4553133-v1` tách dữ liệu cá nhân khỏi edition sample; file cũ giữ nguyên, chưa migration tự động. Chỉ báo lưu sau AtomicFile commit/readback thành công; giữ transaction lỗi để retry và giữ tham chiếu chưa resolve.

Tìm kiếm có cache chuẩn hóa, chạy ngoài main thread; alias còn giới hạn, chưa duyệt glossary toàn bộ. Góp ý có form và transport chuẩn bị; mailbox anhtt.coder@gmail.com đã chốt, Google deployment/live delivery chưa có; không báo gửi thành công giả. Footer chọn câu khác mỗi lần vào Cài đặt từ tab khác; chưa nghiệm thu pool chính văn release.

## Build và xác minh

Theo [báo cáo phase](../06-quality/android-foundation.md) để có đầy đủ environment, log và kết quả đúng build. Với Python3.10+, JDK tương thích và SDK36 đã cấu hình:

```powershell
python scripts/android/prepare_full_content.py
python scripts/android/prepare_full_content.py --output-dir app/src/debug/assets
.\gradlew.bat --gradle-user-home .tooling/gradle-home :core:test :app:assembleDebug :app:lintDebug :app:assembleDebugAndroidTest --no-daemon --console=plain
python scripts/android/run_device_tests.py --adb <duong-dan-adb> --serial <emulator-danh-rieng>
python scripts/android/collect_evidence.py
python scripts/docs/validate_baseline.py
```

Collector cần successful build log và log release guard đúng đường dẫn; làm theo hướng dẫn phase. Không chạy sample packager để thay gói hiện hành. Instrumentation xóa dữ liệu chỉ package phát triển trên serial chỉ định; chỉ dùng emulator test riêng. Serial evidence là `emulator-5580` API35; không thao tác `emulator-5554/5556` của công việc khác. Chủ dự án đã đồng ý SDK terms và cho phép cài/build; không hỏi lại trong phạm vi này.

Để nói implemented: dẫn source/symbol và build. Để nói tested: dẫn case/TEST, source/APK/data hash, device/network và kết quả. Registry giữ 15 nhóm nghiệm thu TEST-A chưa chạy đầy đủ; component checks không hoàn thành các nhóm này. Release build bị chặn khi chưa có gói được duyệt/có quyền; không gỡ guard để tạo release giả.

## Blocker và bước tiếp theo

1. **Nội dung:** gói đầy đủ phạm vi PDF, chưa hiệu đính toàn bộ, xác minh edition/license/reviewer. Source map/QA bảo toàn mọi dòng và phần thân; không chứng nhận nghĩa/ranh giới chú thích. Tiêu đề/chú dẫn giữa câu chưa tách đầy đủ bằng typography, còn nằm trong văn bản đơn vị; đây là gap FR-04/BR-04 trước release. Giữ chữ Hàn/ký hiệu nguồn.
2. **Nhãn câu:** bốn dải ghép cùng một văn bản; QA liệt kê15nhãn không xuất hiện trong bản trích. Không chèn từ bản khác, tự đánh số lại hoặc bịa câu cho đủ tổng số.
3. **Quality:** còn kiểm thử vòng đời/process death/upgrade/retry UI, TalkBack/font200%, thiết bị thật, NFR full corpus/1.000bookmark, privacy/backup, UAT. Lint warnings chi tiết ở report.
4. **Góp ý:** recipient đã chốt D-19; cần chủ tài khoản cấp OAuth/Deploy Apps Script và URLexec, kiểm thư thật/retention trước nghiệm thu. Không yêu cầu mật khẩu hoặc tự gửi thư thử.
5. **Delivery:** Git chưa có metadata truy cập được; branch/commit/status unavailable. Chưa init/commit/push/public release. Public identity/signing/store account/CI còn mở.
6. **Thiết kế:** Figma gốc lỗi ô số/chưa sync sửa cuối; đối chiếu UX current, không coi Figma screenshot là native test.

Có thể tiếp tục kiểm thử và hoàn thiện các lát cắt MVP theo nhiệm vụ coding đã giao. Quyết định nội dung/vận hành hoặc đổi scope cần nguồn/quyết định đúng vai trò trước bước phụ thuộc. Không hỏi lại framework đã có ADR; không công khai corpus/phát hành khi gate chưa đạt.

## Cập nhật và bàn giao tiếp

Theo [change control](change-control.md): nguồn → impact → quyết định → docs/IDs → implementation → verification → release. Giữ stable IDs/một bộ current spec. Trước thay report đã bàn giao, archive đúng run/hash và lý do. Không dựng lại kết quả từ trí nhớ.

Sau thay code: build/test đúng surface, cập nhật registry/traceability/evidence; không refresh manifest để che source lệch report. Sau thay docs: chạy validator. Không lưu credential/PDF password, sửa snapshots/raw hoặc tự init/push/publish. Khi có Git checkout thật, ghi commit/branch thực; manifest chỉ kiểm toàn vẹn file.

## Lịch sử delta0.3.0-full

D-18/CHG-005 sửa tên cài/launcher, copy Về Ngôi lời, footer theo lần vào, tap câu/helper, picker chương hiện tại, highlight và bỏ clearbutton. Xem UX/các AC mới. Gói cùng edition v1 và schema state nên cài đè giữ bookmarks/vị trí, không xóa dữ liệu người dùng. Có555hiệu đính khoảng trắng theo [ADR-005](../decisions/ADR-005-editorial-spacing-overlay.md), giữ nguyên raw; còn1291ứng viên chưa review. Góp ý có [đề xuất cụ thể](../07-feedback/feedback-service-proposal.md), chưa có endpoint/account/retention được chọn. Build/test phase0.3 lấy từ archive, không dùng75test0.2 để chứng minh delta.

## Phase0.4 — chuẩn bị kênh email

Recipient đã xác nhận **anhtt.coder@gmail.com**, giữ form theo PO. Android có FeedbackSession/Gateway và trạng thái gửi/lỗi/receipt; backend Apps Script MailApp và12mocktests tại `backend/feedback-apps-script/`. [ADR-006](../decisions/ADR-006-feedback-email-apps-script.md) và [hướng dẫn kích hoạt](../../backend/feedback-apps-script/README.md) ghi đủ thao tác không cần chat.

Bước phụ thuộc tiếp theo: chủ tài khoản Google tạo project/cho phép send-mail scope và Deploy Web app Execute asMe/Anyone, gửi URLexec. Không yêu cầu password/token. Build với -PfeedbackEndpoint=URLthật; mặc định empty nên chưa gửi được và không giả xác nhận. Cần user/PO ủy quyền thử mail thật, đối chiếu receipt trong mailbox trước đóng AC-12.4. Không coi12mocktests hoặc APK build thành công là Google/live delivery đã được nghiệm thu. Giới hạn quota/spam/uncertain24h, quyền mạng và retention trong README/ADR.

## D-21 / CHG-008 — version cố định

Đọc [version policy](../05-delivery/versioning-policy.md) trước mọi build. Source debug mặc định0.1.0-dev/code5 giữ nguyên đến publish đầu tiên; artifact phân biệt bằng timestamp/SHA/source. Store mục tiêu1.0.0/code1 nếu chưa dùng, hoặc mã tiếp theo đúng Console. Không giảm debug code, không đổi package để reset mã, không coi mục tiêu1.0.0 là đã publish. Chưa build mới theo PO. Docs1.1.3 và contentRevision độc lập app version.

## Bàn giao sau build0.1.0-dev / CHG-009

Đọc [latest APK](../06-quality/latest-apk.md), report build/instrumentation có hash trước khi sửa tiếp. APK mới cùng package/signer, code5; giữ version0.1.0-dev theo D-21. D-22 thay bỏ X tại D-18: có X, gợi ý thật và bảng Aa theo prototype, thanh Chương N/picker ba bước. Việc kế tiếp là PO thử APK trên máy thật; không tự upload hoặc gửi mail thử. Tiếp tục sửa theo feedback cụ thể; mọi build mới giữ tên version, dùng runID/SHA riêng và không ghi đè evidence này. Source chưa có Git metadata. Ngày26/10, source dùng Theme.labelSmall12sp nên số câu13sp, đậm; tài liệu11→12 trước đó đã sửa theo source.

Build local phải dùng cùng debug keystore của bản đang cài, đặt biến BIBLEAPP_DEBUG_KEYSTORE tới key có sẵn bên ngoài repo, Android home/AVD trong .tooling. Không commit/copy key vào docs. Kiểm apksigner certificate giống artifact cũ trước gửi bản cài đè. Không giảm versionCode phát triển; không dùng key mới khiến phải gỡ app.

## D-23 / CHG-010 chưa build

Đọc [delta/evidence](../06-quality/search-enhancements.md), catalogue66mã và ADR-008. Không dùng report30Android của APK trước để báo lịch sử/IME/label mới đạt. Giữ0.1.0-dev/code5; chờ PO yêu cầu build. Bước build sau phải kiểm persist/restart/migrate schema1,cap3/de-dup/X/IME/mở kết quả/retry/delete,nhãn66sách và ranking. Không đổi matching thành exact phrase filter.

## D-24 / CHG-011

Đọc [feedback/helper evidence](../06-quality/feedback-required-email.md) trước tiếp tục. Email nay mandatory, không dùng optional spec cũ. Gate bên ngoài: deployment hiện thiếu doGet, chưa gửi được end-to-end; Code.gs sẵn sàng để chủ tài khoản cập nhật đúng version theo README. Không gửi mail hoặc deploy từ agent khi chưa có task/quyền phù hợp. Source D-23+D-24 chưa build; giữ0.1.0-dev/code5. Verify IME/history và helper persistence cùng schema1 migration ở build sau được PO yêu cầu.

## D-25 / CHG-012 — màu sáng

Đọc [palette evidence](../06-quality/light-palette.md). Khi PO yêu cầu build: compile/lint rồi kiểm ảnh Đọc/search/picker/Aa/settings/form/dialog/light-system ở cùng viewport như prototype. Kiểm background/surface/default containers/focus/disabled/scrim, dark không hồi quy. Static comparison không là renderer test; chưa build APK và vẫn giữ version0.1.0-dev/code5. Giữ highlight tìm kiếm vàng/đậm theo FR-08, không tự đổi sang green từ CSS prototype cũ.

## Handover sau build D-23–D-25

Đọc latest-apk.md và reports/builds/20261026-search-feedback-light-02/build.json trước tiếp tục. Version vẫn0.1.0-dev/code5, same signer.36Android PASS gồm IME→X→history3, lưu file/legacy đọc, email required/error gateway, hintdismiss và Aa/picker;59JVM cachedPASS với core không đổi;13backendmocks PASS. UI ảnh mới đã review, corpus/APK/signature/checksum có report riêng. Lần test đầu36cases có1failure do test đọc AtomicFile đồng thời lúc ghi, đã giữ nguyên evidence và sửa riêng test quan sát post-commit ViewModel; rerun toàn bộ đạt, không sửa app để che test. Lệnh cài đã update-r không uninstall rồi harness chỉ reset app của emulator task để cách ly; không nhận mọi migration/process-death đã đạt.

Bước tiếp: PO thử APK trên thiết bị thật. Email thật vẫn chưa nghiệm thu; GET gần nhất thiếu doGet, chủ script cần recovery/deployment và xác nhận receipt/mailbox; không tự gửi mail từ agent. Public release/content rights/TalkBack/200%font/performance/device matrix còn mở. Mọi build sau giữ version, runID/hashes mới; không ghi đè reports/01failed,02passed hoặc artifacts. Workspace vẫn chưa có Git metadata.
