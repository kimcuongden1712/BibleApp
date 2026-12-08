# Baseline yêu cầu NL-REQ-1.1

**Hiện hành29/10, docs1.1.12 — tiếp tục D-29/CHG-015:** URL Google Sites do PO cung cấp đã tích hợp vào source; [quan sát trang, kiểm chứng và việc còn mở](../releases/1.0.0/privacy-policy-publication.md). Policy công khai còn đoạn draft/retention chưa chốt; source mới chưa có device test hoặc AAB ký.

**Hiện hành D-29, docs1.1.11:** chuẩn bị ký upload, xác nhận Console Personal theo lời PO; baseline yêu cầu NL-REQ-1.1 giữ nguyên, chưa phê duyệt phát hành. Xem [hướng dẫn và trạng thái](../releases/1.0.0/upload-signing.md).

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


NL-REQ-1.1 cập nhật **26/10/2026**, kế thừa NL-REQ-1.0 thiết lập25/10/2026 và delta D-18. Sản phẩm: **Ngôi lời: Bible Kinh Thánh**. Phạm vi: Android MVP1.0 trong kế hoạch; chưa phát hành công khai.

## Trạng thái và căn cứ

**Nội dung yêu cầu được chủ dự án xác nhận là final.** Baseline này hợp nhất các nội dung đã thống nhất thành bộ đặc tả dùng cho triển khai; không còn là đề xuất chỉ làm audit. Căn cứ trực tiếp là chỉ đạo của chủ dự án ngày 25/10/2026:

> “hiện tại nội dung yêu cầu đã chốt final, và cần chỉnh sửa lại toàn bộ document … là một Requirement hoàn chỉnh … Sau khi đã có baseline hoàn chỉnh thì thực hiện viết tài liệu handover cho phase hiện tại, rồi sau đó mới tiến hành coding”

Xác nhận trên áp dụng cho nội dung và phạm vi yêu cầu hiện tại. Không được diễn giải thành xác nhận ứng dụng đã được code, mọi kiểm thử đã đạt, nội dung đã có giấy phép hoặc chủ dự án đã review từng checksum mới tạo. Việc biên tập hợp nhất không được tự bổ sung quyết định sản phẩm khác với nguồn này.

| Loại trạng thái | Giá trị hiện tại |
|---|---|
| Phạm vi sản phẩm | Final theo xác nhận chủ dự án; Must/Deferred được phân biệt trong đặc tả |
| Bộ tài liệu | Revision1.1.8; kế thừa NL-REQ-1.0 và thay đổi PO tại D-18/CHG-005 ngày26/10/2026 |
| Thiết kế tương tác đã có | HTML prototype 0.3.0; Figma gốc còn chờ đồng bộ |
| Android implementation | Kotlin/Compose đã có; tích hợp toàn bộ dữ liệu PDF nội bộ. Build/test theo [báo cáo phase](../06-quality/android-foundation.md); chưa nghiệm thu toàn MVP |
| Release/UAT | Chưa phát hành/chưa nghiệm thu native |
| Git branch/commit | Không xác định: workspace không có Git metadata truy cập được |

Các lựa chọn triển khai còn mở nằm trong [đặc tả kỹ thuật](../04-architecture/technical-specification.md). Chúng không làm bộ yêu cầu trở lại trạng thái chưa chốt; agent phải giải quyết chúng đúng giai đoạn, không tự nhận chúng đã được lựa chọn từ trước.

## Phạm vi tài liệu

[Mục lục SSOT](../README.md) chỉ rõ nơi có thẩm quyền theo từng chủ đề. [Manifest baseline](baseline-manifest.json) ghi revision và checksum các file hiện hành, artifact thiết kế/evidence liên quan, cùng manifest lịch sử. Không dùng số phiên bản prototype, dữ liệu hoặc từng báo cáo làm số phiên bản release Android.

Tên, nhóm mục tiêu và định hướng offline được giữ theo nguồn chủ dự án. FR-01–17, NFR-01–08, BR-01–13, US-00–11 và các AC cũ giữ ID. Thêm FR-18/US-12 cho góp ý, FR-19/US-13 cho footer ngẫu nhiên; giữ FR-11–14 ngoài MVP. Định nghĩa đầy đủ chỉ nằm tại [sản phẩm](../01-product/product-specification.md) và [backlog](../02-requirements/backlog.md).

## Cách xử lý những mâu thuẫn đã phát hiện

| Điểm | Kết luận trong baseline | Căn cứ/giới hạn |
|---|---|---|
| Thông tin nguồn và mục nguồn trong Cài đặt | Không có entry Nguồn Kinh Thánh; metadata ấn bản/quyền vẫn là dữ liệu và điều kiện phát hành. Chưa tạo một trang attribution thay thế không có trong thiết kế | Chỉ đạo UI mới nhất; D-14. Vị trí hiển thị attribution bắt buộc nếu giấy phép yêu cầu cần xác định khi xác minh nội dung |
| Dòng trạng thái khi chọn câu | Bỏ khỏi hộp xem/lưu câu; giữ địa chỉ và chính văn | Chỉ đạo UI và HTML v0.3 |
| Android còn ghi là đề xuất | Android là nền tảng hiện tại. Kotlin/Compose, min SDK 26 đã chọn trong coding | D-16; ADR-001, lựa chọn triển khai theo nhiệm vụ được giao |
| Góp ý/footer chỉ có ở task thiết kế | Đưa vào FR/US/AC, UX, test plan và traceability của MVP | Chỉ đạo bổ sung và xác nhận nội dung final; D-15/D-17 |
| Tham số form/cadence | Ghi các quy tắc hiện có trong thiết kế v0.3, kèm nguồn thiết kế; không coi prototype preview là dịch vụ nhận góp ý | Endpoint, vận hành và retention là quyết định triển khai còn mở |
| HTML/Figma khác nhau | UX spec hiện hành quy định hành vi; HTML v0.3 là ví dụ có tương tác. Figma nguyên bản được giữ, không được dùng phần cũ để ghi đè yêu cầu mới | Figma còn issue ô số và sync; không sửa asset trong đợt tài liệu |
| Chữ/lề/font có nhiều giá trị | Tokens hiện hành là nơi định nghĩa giá trị định lượng; UX mô tả vai trò và cách thích ứng | Kiểm tra font native/safe-area vẫn là công việc triển khai |
| Trạng thái test cũ | Giữ snapshot hiện tại 25+4 với hash khớp HTML; các báo cáo v0.1/v0.2 đã mất snapshot được ghi unavailable | Không dựng lại kết quả lịch sử từ suy đoán |
| Code và tài liệu bị hiểu là đã triển khai native | Tách yêu cầu, prototype evidence, native component checks và nghiệm thu MVP | Đã có native source/build; bằng chứng từng phần không hoàn thành toàn bộ AC |

## Lịch sử và khả năng khôi phục

- [Snapshot trước hợp nhất](../history/pre-baseline-1.0/README.md) giữ **88 file nguyên byte**, kèm checksum và cây đường dẫn cũ. Các tài liệu task trước đây được thay tại đường dẫn cũ bằng trang dẫn đến đặc tả mới; bản gốc nằm trong snapshot.
- [Snapshot docs 1.0.0](../history/NL-REQ-1.0-docs-1.0.0/manifest.json) giữ 35 file baseline trước cập nhật code trong ZIP có checksum từng member. [Evidence sample](../../reports/history/android-0.1.0-sample.manifest.json) được giữ trước khi thay dữ liệu đầy đủ.
- [Audit Stage 1–2](../audits/2026-10-25/README.md) được giữ như hồ sơ lịch sử. Cổng “chờ cho phép hợp nhất” của audit đã được thay bằng chỉ đạo final hiện tại; không áp dụng lại cổng đó cho việc biên tập lần này.
- Các assets và source prototype, script dữ liệu/test, corpus trong `design/`, `scripts/`, `output/` được giữ; chỉ README hướng dẫn có thể được cập nhật. Kiểm tra bảo toàn và link nằm trong [báo cáo xác minh](validation-report.json).
- Chưa có Git checkout, vì vậy manifest là bằng chứng toàn vẹn file, không phải lịch sử commit và không được gọi là “working tree sạch”. Cần xác định/thiết lập Git trong giai đoạn chuẩn bị coding; không init, commit hoặc push trong nhiệm vụ tài liệu.

## Thay đổi từ đây

| Revision | Thay đổi | Nguồn |
|---|---|---|
| NL-REQ-1.0 / docs 1.0.0 / 25/10/2026 | Baseline hợp nhất đầu tiên từ tài liệu rời và thiết kế HTML 0.3; giữ IDs cũ, thêm FR-18/19, US-12/13 và AC tương ứng; nối kỹ thuật, test, traceability và handover | Chỉ đạo final của chủ dự án, D-17; bản trước là tài liệu thành phần, không tự gọi là một baseline đã duyệt |
| NL-REQ-1.0 / docs 1.0.1 / 26/10/2026 | Cập nhật source/build Android, ADR-001–004, gói toàn bộ PDF nội bộ, test/evidence và handover. Không sửa định nghĩa yêu cầu/AC | Chủ dự án yêu cầu code, đồng ý SDK, yêu cầu dùng dữ liệu đầy đủ; kiểm chứng ở báo cáo phase |

Thực hiện [quy trình quản lý thay đổi](change-control.md). Version 2/3 được quản lý bằng change/decision IDs và delta; không sao chép toàn bộ đặc tả thành các bản cạnh tranh. Release phải có record và evidence thật trước khi chuyển trạng thái sang released.

Điểm chuyển giao sau baseline là [handover phase hiện tại](agent-handover.md). Tài liệu này không cấp phép tự xuất bản app, thay quyền nội dung, hoặc coi các quyết định kỹ thuật mở là đã được chủ dự án chốt.

## Delta NL-REQ-1.1 —26/10/2026

PO đã yêu cầu trực tiếp các thay đổi UI/cadence/copy/data của D-18; phạm vi đó được dùng để sửa code, không cần suy approval từ tài liệu AI. Đây không phải signoff từng checksum/test/UAT/release. NL-REQ-1.0 và code/evidence trước đổi được giữ tại [snapshot1.0.1](../history/NL-REQ-1.0-docs-1.0.1/manifest.json).

NL-REQ-1.1 giữ19FR/8NFR/13BR/14US; sửa FR-08/19, BR-04, AC-05.5/13.3; thêm5AC thành63, không đánh lại ID. D-18 thay footer theo phiên bằng mỗi lần vào Cài đặt và bỏ clearbutton theo PO. Góp ý service vẫn là đề xuất, không đánh dấu đã chốt. [ADR-005](../decisions/ADR-005-editorial-spacing-overlay.md) ghi555sửa khoảng trắng và giới hạn1291ứng viên cần review. Docs revision1.1.0; native0.3.0-full chưa publicrelease.

## Docs1.1.1 / D-19

Ngày26/10: recipient Góp ý được PO xác nhận, form giữ nguyên; chuẩn bị Android/Apps Script theo ADR-006, không sửa FR/US/AC hoặc baseline1.1. Snapshot [docs1.1.0+source](../history/NL-REQ-1.1-docs-1.1.0/manifest.json) giữ122file trước thay đổi. Revision này chưa có Google deployment hoặc end-to-end email.

## Docs1.1.2 / D-20

Yêu cầu PO đổi entry picker, font/heading và icon; AC giữ63IDs, sửa hành vi AC-01.3/01.6/02.5/07.1. Snapshot [docs1.1.1](../history/NL-REQ-1.1-docs-1.1.1/manifest.json) giữ136files; [source trước heading](../history/pending-before-headings-2026-10-26/manifest.json) giữ47files pending. Chưa build theo PO; không là release/UAT/hash-specific signoff.

## Docs1.1.3 / D-21

CHG-008 chuẩn hóa chính sách app version theo PO, không sửa FR/US/AC. [Snapshot1.1.2](../history/NL-REQ-1.1-docs-1.1.2/manifest.json) giữ158files trước thay đổi. Không có build/test Gradle mới hoặc publish; app version không đồng nghĩa revision tài liệu.

## Docs1.1.4 / D-22 và APK nội bộ

PO cho phép build rồi yêu cầu delta prototype; cập nhật FR-08/AC hiện hành theo D-22, giữ IDs. Snapshot [1.1.3](../history/NL-REQ-1.1-docs-1.1.3/manifest.json) giữ159files trước task. [Latest APK](../06-quality/latest-apk.md) có source/APK/test hash; không là hash-specific PO signoff, public release hoặc duyệt chính văn.

## Docs1.1.5 / D-23

PO duyệt CHG-010, sửa chi tiết yêu cầu có nguồn;19FR/14US/63AC giữIDs. Snapshot [1.1.4](../history/NL-REQ-1.1-docs-1.1.4/manifest.json) giữ187files trước delta. Source chưa build theo PO, không là release/UAT/signoff checksum.

## Docs1.1.6 / D-24

PO đổi email bắt buộc/helper; giữ19FR/14US/63AC IDs. Snapshot [1.1.5](../history/NL-REQ-1.1-docs-1.1.5/manifest.json) giữ200files trước đổi. Local59JVM/13mocks không đóng release/native/live-email gate.

## Docs1.1.7 / D-25

PO yêu cầu palette sáng theo prototype; không thêm FR/US/AC, chỉ UX và mapping source. Snapshot [1.1.6](../history/NL-REQ-1.1-docs-1.1.6/manifest.json) giữ212files trước đổi. Static24role comparisons PASS, native NOT_RUN; không release/UAT/signoff.

## Docs1.1.8 — build D-23–D-25 theo PO

Không đổi yêu cầu. Snapshot [1.1.7](../history/NL-REQ-1.1-docs-1.1.7/manifest.json) giữ214files trước build. [Latest APK](../06-quality/latest-apk.md) ghi36Android PASS/59JVM cached/13mock, failure+recovery và source/APK hash. Không là UAT/signoff/public release hoặc mail delivery approval.
