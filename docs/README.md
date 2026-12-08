# Bộ đặc tả hiện hành — Ngôi lời: Bible Kinh Thánh

**Hiện hành docs1.1.13 — D-29/CHG-015:** PO chốt giữ thư hỗ trợ tối đa12tháng, nhận yêu cầu xóa qua email, ngày hiệu lực/cập nhật29/10/2026. Local policy đã cập nhật; chưa xác minh website được xuất bản lại. [Chi tiết](releases/1.0.0/privacy-policy-publication.md). Không có SLA30ngày được phê duyệt.

**Hiện hành29/10, docs1.1.12 — tiếp tục D-29/CHG-015:** URL Google Sites do PO cung cấp đã tích hợp vào source; [quan sát trang, kiểm chứng và việc còn mở](releases/1.0.0/privacy-policy-publication.md). Policy công khai còn đoạn draft/retention chưa chốt; source mới chưa có device test hoặc AAB ký.

**Hiện hành D-29 / CHG-015 — 29/10/2026, docs1.1.11:** PO xác nhận đã hoàn tất xác minh tài khoản, listing và App content; tài khoản Personal. Đây là thông tin PO cung cấp, chưa kiểm tra Console. Chuẩn bị ký upload và kiểm build local; chưa upload/publish. Xem [hướng dẫn ký và trạng thái](releases/1.0.0/upload-signing.md). Những trạng thái pending tài khoản bên dưới là lịch sử trước D-29.

**Hiện hành29/10 — docs1.1.10, D-28/CHG-014:** JSON/manifest cho release và loader theo variant đã chuẩn bị; [source/build/evidence](06-quality/release-content-packaging.md). Giữ PDF/checksum/edition; không tự xác nhận quyền/duyệt/publish. Các trạng thái release bị chặn vô điều kiện bên dưới là lịch sử trướcD-28.

## Lịch sử trước D-28

**Hiện hành29/10/2026 — docs1.1.9, D-26/D-27/CHG-013:** chuẩn bị GooglePlay; Dev7Jobs/18+/ViệtNam; bỏ form/gửi góp ý trong app, chỉ hiển thị email. [Policy/listing/release và handover](releases/1.0.0/README.md). Các trạng thái build/email bên dưới là lịch sử trước delta; D-27 đã build kiểm chứng debug36cases; latest-apk dẫn artifact mới, chưa phải AAB phát hành. Baseline NL-REQ-1.1 giữ; chưa duyệt public release/quyền.

## Lịch sử trước D-27

**Build hiện hành theo PO:** APK0.1.0-dev/code5 gồm D-23–D-25 đã build/lint và kiểm thử Android. [Artifact/evidence/bàn giao](06-quality/latest-apk.md). Chỉ dẫn chưa build trước đó đã được thay bằng yêu cầu build mới; không gửi mail hoặc publish.

**Lịch sử trước build D-25/CHG-012:** đã sửa source màu sáng theo prototype; [mapping/evidence](06-quality/light-palette.md). Các sửa D-23/D-24 cũng chưa nằm trong APK đã giao.

**Lịch sử trước build D-24/CHG-011:** email bắt buộc, helper có khung/icon/X; endpoint thực tế missing doGet, cần chủ tài khoản cập nhật deployment. [Evidence và bước tiếp theo](06-quality/feedback-required-email.md). Không có thư thử hoặc APK mới.

**Lịch sử trước build D-23/CHG-010:** Mã66sách, lịch sử3mục và ranking cụm từ đang ở source. [Delta/evidence/bàn giao](06-quality/search-enhancements.md). APK0.1.0-dev đã giao vẫn là bản trước delta này; không dùng test cũ chứng minh source mới.

**Hiện hành:** đã build APK **0.1.0-dev/code5** gồm D-20/D-22, có kiểm thử emulator. Xem [APK/evidence và bàn giao](06-quality/latest-apk.md). PO đã cho phép build; lệnh chưa build trước đó được thay thế. Chưa publish Google Play.

## Lịch sử trước build — D-20 / CHG-007

Ngày26/10/2026: revision tài liệu **1.1.8**, baseline yêu cầu vẫn NL-REQ-1.1. [Hồ sơ thay đổi và kiểm chứng](06-quality/pending-source-changes.md) là điểm vào cho delta mới. Tại revision trước, PO yêu cầu **chưa build APK mới**; không dùng kết quả0.4.0 để chứng minh source hiện tại đã chạy trên Android. Chưa cập nhật Figma/HTML hoặc phát hành. File gốc/snapshot được giữ.


**NL-REQ-1.1, 26/10/2026.** Điểm vào chính thức của SSOT. Người mới đọc theo thứ tự dưới để hiểu ứng dụng mà không cần chat, phiên Figma hoặc bộ nhớ coding agent.

| Thứ tự | Tài liệu | Thẩm quyền nội dung |
|---|---|---|
| 1 | [Sản phẩm](01-product/product-specification.md) | Vision, GOAL, người dùng, MVP/exclusions, FR/NFR/BR, rủi ro |
| 2 | [Nghiên cứu và quyết định](01-product/research-and-decisions.md) | Dữ kiện C, giả định A, research plan, D decision register, tên/ASO |
| 3 | [Backlog và nghiệm thu](02-requirements/backlog.md) | US/AC, priority, dependency, target và implementation status |
| 4 | [UX/UI](03-ux-ui/ux-specification.md) | F screens, UF flows, state/copy, component, accessibility và UX findings |
| 5 | [Kỹ thuật](04-architecture/technical-specification.md) | Code/data flow đã có, hợp đồng triển khai, dependency và quyết định mở |
| 6 | [Chuẩn bị nội dung](04-architecture/content-preparation.md) | Quy trình PDF, schema/provenance, PDF-AC và điều kiện license/duyệt |
| 7 | [Android và lộ trình](05-delivery/platform-and-roadmap.md) | Nền tảng, R0–R4 milestones và release gates |
| 8 | [Kiểm thử](06-quality/verification.md) | Strategy, coverage và limitations; [TEST registry](06-quality/test-registry.json) định nghĩa case IDs/evidence |
| 9 | [Góp ý/thay đổi](07-feedback/feedback-and-changes.md) | FB/CHG, chronology, nguồn PO/user và tác động tới version sau |
| 10 | [Baseline](00-governance/baseline.md), [quản trị](00-governance/change-control.md) | Xác nhận final, thẩm quyền, status, ID, version, change và evidence |
| 11 | [Handover](00-governance/agent-handover.md) | Phase hiện tại, việc tiếp theo, blocker và cách xác minh |

[Ma trận truy vết](02-requirements/traceability.csv) nối GOAL/evidence → FR/NFR/BR/PDF-AC → US/AC → UX/component → TEST → release target. Đây là quan hệ, không phải một chuẩn yêu cầu thứ hai. NOT_RUN/MISSING/DEFERRED/NOT_IMPLEMENTED luôn được ghi rõ.

## Phiên bản và hiện trạng

Baseline yêu cầu **NL-REQ-1.1** chứa nội dung đã chốt; revision tài liệu **1.1.8** có [manifest](00-governance/baseline-manifest.json) và [validation](00-governance/validation-report.json). [Bản Android nội bộ](06-quality/android-foundation.md) dùng toàn bộ 66 sách/1.189 chương từ PDF; chưa nghiệm thu toàn bộ MVP hoặc phát hành công khai. HTML **0.3.0** vẫn dùng 4 chương/113 câu mẫu để tham khảo thiết kế. Corpus đầy đủ còn chờ hiệu đính/quyền; “MVP 1.0” là target kế hoạch.

Yêu cầu final không đồng nghĩa đã code, test, duyệt quyền hoặc phát hành. Mỗi tài liệu tách approval khỏi implementation và giữ các quyết định kỹ thuật mở đúng trạng thái.

## Assets và nguồn cũ

[Asset guide](../design/README.md) dẫn tới [HTML](../design/prototype.html), [tokens](../design/tokens.json), [overview](../design/mockup-overview.png) và Figma. UX spec quy định hành vi; tokens quy định giá trị thị giác. Figma cũ không ghi đè yêu cầu mới. [Data guide](../output/bible/README.md) dẫn tới outputs, không tạo một đặc tả khác.

Các file docs gốc từ 01 đến 10 là trang chuyển hướng; bản gốc nguyên vẹn ở [history](history/pre-baseline-1.0/README.md). [Audit](audits/2026-10-25/README.md) được giữ như lịch sử trước chỉ đạo final.

Đối với version 2/3: giữ IDs, source/rationale, delta/CHG/D/ADR và evidence trong một bộ current spec. Theo [change control](00-governance/change-control.md), không tạo nhiều PRD cạnh tranh hoặc xóa lý do quyết định.

Góp ý: D-19 xác nhận mailbox, ADR-006 có code Android/Apps Script chờ kích hoạt. Xem [hướng dẫn một lần](../backend/feedback-apps-script/README.md); chưa gửi mail thật.

Chính sách version app hiện hành: [D-21 / versioning](05-delivery/versioning-policy.md). Version phát triển cố định0.1.0-dev; không tăng theo task.
