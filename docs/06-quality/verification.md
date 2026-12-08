# Kiểm thử, bằng chứng và điều kiện nghiệm thu

Revision tài liệu 1.1.0, 26/10/2026 — baseline yêu cầu [NL-REQ-1.1](../00-governance/baseline.md). Tài liệu này quy định cách kiểm chứng; định nghĩa yêu cầu/AC nằm tại [sản phẩm](../01-product/product-specification.md) và [backlog](../02-requirements/backlog.md).

## Hiện trạng chính xác

Bản0.4.0-full có52JVM+37Python+27Android+12backendmock=128PASS, lint0error/6warning, API35/airplane. [Summary](../../reports/android/native-summary.json) và [phase report](android-foundation.md) ghi đúng source/APK/content hash. Địa chỉ anhtt.coder@gmail.com đã chốt; Android và Apps Script code đã chuẩn bị nhưng endpoint mặc định trống, Google OAuth/deployment/live mailbox delivery chưa kiểm chứng. Không coi backendmock là gửi email thật. Corpus66sách/1189chương vẫn cần proofreading/license.

Lịch sử failed runs0.2 và0.3 được giữ ở [báo cáo phase](android-foundation.md). Run0.3 đầu có21PASS/1FAIL do assertion gồm cả label TextField; EditableText đúng đã được kiểm riêng, rebuild và chạy lại22PASS. Không che failed run hoặc dùng evidence cũ thay delta mới.

Run sample ngày 26/10 có **25 JVM + 12 fixture + 9 native instrumentation = 46 PASS**, lint 0 error/6 warning; chỉ dùng 4 chương/113 câu, API 35, airplane mode. Evidence cũ đã giữ tại [archive sample](../../reports/history/android-0.1.0-sample.zip) và [manifest checksum](../../reports/history/android-0.1.0-sample.manifest.json); nó không phải evidence của bản đầy đủ.

Đã có báo cáo kiểm thử **web prototype** ghi 25 nhóm chức năng/giao diện và 4 nhóm fault-injection đạt, không lỗi JavaScript. Hai báo cáo khớp SHA-256 HTML `c8a2240f70c77e93929faa6b3452b10f8e79e6c796a71030a91dc513a985299c`. Đợt hợp nhất tài liệu trước phase code chỉ đọc test code, kiểm tra hash/case và in-memory assembly; các browser tests **không chạy lại** trong phase Android này.

Đã giữ evidence tại thời điểm hợp nhất trong snapshot bất biến:

- [25 nhóm kiểm tra](../history/pre-baseline-1.0/files/design/prototype-qa.json).
- [4 nhóm lỗi lưu/thử lại](../history/pre-baseline-1.0/files/design/prototype-failure-qa.json).
- [HTML được kiểm tra](../history/pre-baseline-1.0/files/design/prototype.html), [script chính](../history/pre-baseline-1.0/files/scripts/verify_prototype.cjs), [script fault-injection](../history/pre-baseline-1.0/files/scripts/verify_prototype_failures.cjs).
- [Manifest lịch sử](../history/pre-baseline-1.0/manifest.json) xác minh byte của các file đã lưu. Việc lưu script hiện tại không chứng minh báo cáo lịch sử đã ghi đủ hash script hoặc runtime versions; các trường còn thiếu không được suy diễn.

Reports v0.1/v0.2 từng được tài liệu cũ dẫn đã bị ghi đè trước audit. Snapshot của những báo cáo đó chưa tìm thấy; không tạo lại kết quả lịch sử. Snapshot v0.3 hiện tại là bằng chứng quan sát được, không phải kết quả native.

## Test registry và trạng thái

[test-registry.json](test-registry.json) đăng ký ID/case/source/requirement/evidence. Tổng172item:29browserRECORDED_PASS,128component/native/mockPASS,15full-acceptanceNOT_RUN. Giữ ID cũ; không cộng46sample hoặc75full0.2 vào kết quả hiện hành lần nữa.

| Nhóm | Phạm vi | Trạng thái |
|---|---|---|
| TEST-P-001–025 | Reading, picker, bookmarks, search, focus, theme, query/scroll, Settings, feedback preview, footer, viewport/touch targets | `RECORDED_PASS`; case có thật; không rerun trong đợt docs; dữ liệu 4 chương |
| TEST-F-001–004 | Ghi dấu trang lỗi/thử lại, bỏ lưu lỗi, xóa dữ liệu lỗi | `RECORDED_PASS`; Storage.prototype fault injection trong browser riêng; không phải durability database native |
| TEST-A-001–015 | Kế hoạch nghiệm thu đầy đủ Android/content từ AC của MVP | `NOT_RUN` ở cấp nhóm đầy đủ; đã có build và partial foundation tests riêng, không được đổi nhóm thành PASS |
| TEST-JVM | Domain/reference/navigation/sections/search và nhãn gộp | **52 PASS**; JUnit XML đúng run, không thay full-corpus UAT |
| TEST-FIXTURE | Sample-tool và full-content/overlay/schema/provenance/debug boundary | **37 PASS** =12+25; không chứng nhận proofreading/license |
| TEST-ANDROID | Storage/reader/picker/search/settings/loader trên corpus đầy đủ | **27 PASS**, API35/airplane/đúngAPK; chưa bao trùm lifecycle/accessibility/NFR |

Case Android dự kiến theo thứ tự registry: vào đọc offline; metadata/nội dung; điều hướng toàn corpus; lifecycle vị trí đọc; tìm kiếm toàn corpus; dấu trang và lỗi ghi; chữ lớn/tiếp cận; dữ liệu cá nhân/xóa; gói lỗi/cập nhật; nghiệm thu PDF; gửi góp ý thật; footer/hộp câu; hiệu năng; riêng tư/quyền/backup; offline toàn bộ luồng lõi. Đây là các nhóm test cần triển khai, không phải script đã tồn tại.

[traceability.csv](../02-requirements/traceability.csv) nối hai chiều goal/evidence → requirement/rule → US/AC → screen/component → TEST → target release. Một case có thể xác minh một phần nhiều yêu cầu. Có tên case trong ma trận không đồng nghĩa toàn bộ yêu cầu đã được nghiệm thu.

## Các lớp kiểm chứng Android

| Lớp | Nội dung cần kiểm tra | Dữ liệu/evidence cần lưu |
|---|---|---|
| Nội dung | Toàn vẹn manifest, schema, references, Unicode, chính văn/đoạn/chú thích và proofreading | Package checksum, trang nguồn, PDF-AC result, reviewer và quyền |
| Domain/data | Chuẩn hóa tìm kiếm, aliases mơ hồ, biên tham chiếu, uniqueness, transaction/retry và rollback | Expected dataset/query set, unit/integration result và seed có version |
| UI | Các flow F/UF; lỗi/rỗng; focus/back; cỡ chữ, theme, safe area; góp ý/footer | Build/device/OS/font scale, case result, ảnh/video đúng revision |
| Lifecycle/storage | Background, force-stop, reopen, low storage, update/migration và mất tham chiếu | Trạng thái trước/sau, lỗi được inject, dữ liệu đã báo lưu không bị mất |
| Offline | Cài sạch với gói lõi hợp lệ, airplane mode, khởi động lại và mọi tác vụ lõi | Không dùng cache online làm bằng chứng; gửi góp ý cần mạng có lỗi rõ và không chặn đọc |
| Privacy/security | Quyền Android, log/network, nơi lưu/backup, feedback/email và xóa | Chính sách đã chọn, network capture phù hợp, không có dữ liệu đọc trong log mặc định |
| Performance | NFR-01/02 trên full corpus và 1.000 dấu trang | Thiết bị/OS/build, 30 lượt/tác vụ, tập truy vấn, raw timing và p95 |
| UAT | Người dùng Việt hoàn thành đọc/tìm/lưu/hiển thị/góp ý độc lập | Phiếu tác vụ có đồng ý, hoàn thành/lỗi/nhận xét; không bịa interview hoặc thu lịch sử đọc riêng tư |

Run đầy đủ dùng máy ảo riêng `emulator-5580`, API 35 và airplane mode, được ghi trong instrumentation report; không phải kiểm tra thiết bị thật. Chưa có ma trận thiết bị chuẩn hoặc số đo native NFR đầy đủ. Chữ đọc 40 px của prototype không tương đương kiểm tra font hệ thống 200%; DOM semantics/focus không thay TalkBack. Pilot 10 người và các target trong research là kế hoạch đo, không phải số liệu đã đạt.

## Quy tắc evidence

Một run phải ghi: TEST IDs/case names, requirement/AC, app source/build hash, test-script hash, dataset/package version, runtime/device/OS/font/network, thời gian, expected/actual, result và limitations. Giữ failed runs và giải thích fix; không xóa lịch sử chỉ để bảng trạng thái xanh.

- `NOT_RUN`: chưa thực hiện.
- `BLOCKED`: không thể thực hiện, có nguyên nhân/dependency.
- `FAIL`: thực hiện nhưng không đạt.
- `RECORDED_PASS`: report có sẵn được kiểm tra liên kết; chưa khẳng định được rerun độc lập trong phase hiện tại.
- `PASS`: run thật của phase có đủ evidence, đúng build/data/môi trường.
- `DEFERRED/NOT_APPLICABLE`: ngoài phạm vi release, có lý do; không được tính vào tỷ lệ pass.

Không dùng số frame/reaction Figma, file JSON đọc được hay checksum khớp để chứng nhận usability, chính văn đúng toàn bộ hoặc quyền phân phối. Các UX findings hiện hành được quản lý duy nhất tại [UX specification](../03-ux-ui/ux-specification.md).

## Defect và giới hạn hiện còn

1. Figma native còn lỗi ô số, chưa đồng bộ thay đổi; HTML là prototype có kiểm tra riêng.
2. Corpus đầy đủ hiện là gói phát triển chưa hiệu đính/quyền/reviewer. Draft gốc từng báo 40 chương marker issue được giữ nguyên; gói dẫn xuất ghi riêng sửa nhận diện marker có tọa độ nguồn, 4 đoạn gộp và 15 nhãn chưa thấy marker. Tiêu đề/tham chiếu/chú thích còn trong văn bản câu cần review, không tuyên bố toàn bộ chính văn đã đúng.
3. Bản đầy đủ đã build/test với 106 PASS từng phần; 15 nhóm nghiệm thu đầy đủ, NFR/performance/TalkBack/200% font/lifecycle/migration/thiết bị thật chưa hoàn tất. Lint mới còn 6 warning: 3 dependency mới hơn, 2 screenWidth/HeightDp, 1 thiếu icon.
4. Native có form góp ý và thông báo chưa cấu hình nơi nhận; chưa có transport/recipient/retention, không thể nghiệm thu gửi thật.
5. Android đã có wrapper, pinned dependencies/lockfiles và [lệnh build/test](android-foundation.md); chưa có CI. Các script prototype cũ vẫn có đường dẫn máy cần xem xét riêng, không dùng chúng làm cách build Android.
6. Snapshot report v0.1/v0.2 chưa có; historical assertions không được nâng thành current pass.
7. Prototype tách token bằng nhóm chữ/số Unicode, trong khi BR-05 quy định tách truy vấn theo khoảng trắng. Core Android đã dùng khoảng trắng và có test dấu câu PASS; hành vi prototype vẫn là chênh lệch riêng. TEST-A-005 còn cần tập truy vấn/alias toàn corpus được duyệt; không sửa BR-05 theo prototype.

## Điều kiện qua phase và phát hành

Phase sample có ADR/build/46 PASS được giữ như lịch sử. Phase dữ liệu đầy đủ có build và 106 PASS khớp gói `0.3.0-full`; các test kỹ thuật đạt vẫn chưa cho phép phát hành corpus chưa duyệt hoặc đóng story như đã nghiệm thu đầy đủ. Qua từng story phải có implementation và AC evidence đúng phạm vi. Qua release MVP phải đạt toàn bộ Must/NFR được chọn, PDF-AC và quyền nội dung, test thiết bị thật/offline/lifecycle/tiếp cận, feedback delivery đúng, hỗ trợ và chính sách riêng tư phù hợp.

Không còn lỗi mở sai câu, sai chính văn, mất dữ liệu hoặc chặn tác vụ lõi; các hạn chế khác cần ghi rõ và được quyết định. Chủ dự án nghiệm thu release trên build/evidence thực, tách khỏi việc xác nhận yêu cầu final.

## Kiểm tra bộ tài liệu

Chạy `python scripts/docs/validate_baseline.py` bằng Python 3.10+ để kiểm tra links, IDs, AC coverage, registry/traceability, history hashes, baseline manifest và liên kết evidence hiện hành. [Kết quả](../00-governance/validation-report.json) chỉ chứng minh các kiểm tra tài liệu/evidence mà validator thực sự thực hiện; nó không tự chạy lại build hoặc test ứng dụng. Test Android có lệnh và báo cáo riêng trong [báo cáo phase](android-foundation.md).

## D-18 — kết quả cập nhật0.3.0

Currentrun có47JVM+37Python+22Android=106PASS theo summary, không dùng75PASS0.2 làm chứng cứ delta. Registry150item gồm29browserhistorical+106currentPASS+15fullacceptanceNOT_RUN. Các report browser clearbutton/footer phiên đã superseded bởi D-18; không nghiệm thu cadence mới từ report cũ. Native highlight/copy/label/footer/tap/picker và correction example có cases thật; mọi giới hạn và logfailedrun ở [báo cáo phase](android-foundation.md). Docs giữ63AC; chốt yêu cầu không hoàn thành mọi AC.

## D-19 — phase0.4 email

Run0.4 hiện hành có52JVM+37Python+27Android+12backendmock=128PASS, đúng APK/source theo summary. Registry172item gồm29browserhistorical+128currentPASS+15fullacceptanceNOT_RUN. TEST-MAIL là12case backendmock; Code.gs/sourcehash và reportcó thật nhưng chưaGoogledeployment/liveInbox. Các đoạn106PASS/0.3 phía trên mô tả phase UI trước; đối chiếu [current phase](android-foundation.md), không dùng hash/testcount0.3 để nghiệm thu0.4.

FR-18 cótransport/API/mã/idempotency và recipientđãchốt; TEST-A-011 vẫnNOT_RUN với liveemail/retention. Không gửi mail thật trong các tests, không gọi mô phỏng MailApp là production delivery.

TEST-MAIL là12backendmock cases, source và report thật ở backend/feedback-apps-script/test.cjs và reports/feedback/backend-tests.json; không phải Google/live mail tests. Currentrun128PASS thay106PASS phase0.3, các đoạn phase cũ giữ như lịch sử.

## Source mới chưa build theo PO

[Pending source](pending-source-changes.md) ghi riêng D-20 và evidence không cần APK. native-summary.json và TEST registry128PASS chỉ chứng minh artifact0.4.0/source snapshot tương ứng, không chứng minh source hiện tại hoặc AC-02.5 mới. Không chạy lại hay làm mới các kết quả Android cũ. Lần build được PO cho phép tiếp theo phải chạy case picker đã đổi, tiêu đề, số câu và launcher mới rồi cập nhật evidence/registry theo artifact thực.

## Run APK0.1.0-dev hiện hành

[Latest APK](latest-apk.md) thay trạng thái source chưa build: có assemble/lint,30instrumentation API35airplane,28Python và54JVM cachedPASS với core source không đổi. Không dùng128PASS của0.4.0 làm kết quả run mới. Case names/map AC trong build report nối traceability; chưa nghiệm thu rộng MVP,TalkBack/systemfont200% hoặc live email.

## Source D-23 chưa build

[Search enhancements](search-enhancements.md) ghi JVM run mới và Android NOT_RUN. Các report0.4.0 và APK0.1.0-dev là lịch sử của source khác; không refresh test results để báo delta mới đã chạy.

D-24: [feedback/helper evidence](feedback-required-email.md) có59JVM PASS,13mockPASS vàGETmissingdoGet; Android/POST/mailbox NOT_RUN. Không dùng evidence APK cũ chứng minh source mới.

D-25: [light palette](light-palette.md) ghi24static CSS/role comparisons và DarkColorScheme unchanged. Không chạy Android/build/pixel/accessibility; không dùng59JVM/13backendmocks của D-24 làm bằng chứng renderer màu sáng.

## Run D-23–D-25 hiện hành

[Latest APK](latest-apk.md) nối reports/builds/20261026-search-feedback-light-02:36native PASS,59JVM cachedPASS và13backendmocks mới. Run01failed có1test race đọc AtomicFile khi writer đang ghi; source test trước sửa được giữ, rerun02 đủ36PASS. Chưa gửi mail thử, không biến health/error hoặc mock thành delivery thật. Ảnh native đã được xem; đối chiếu màu không phải nghiệm thu mọi pixel/font-scale/accessibility.
