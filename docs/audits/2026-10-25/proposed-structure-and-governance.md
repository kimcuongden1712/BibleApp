# Đề xuất cấu trúc SSOT và quy tắc duy trì

**Trạng thái: Proposed — chưa được chủ dự án duyệt.** Ngày: 25/10/2026. Chỉ là đầu ra Stage 2. Không có đường dẫn canonical dưới đây được coi là đã có hiệu lực chỉ vì xuất hiện trong đề xuất.

## 1. Nguyên tắc tổ chức

Một thông tin chỉ có một nơi định nghĩa có thẩm quyền. Tài liệu khác liên kết đến ID đó, không chép lại một phiên bản yêu cầu riêng. Các snapshot và báo cáo lịch sử được giữ để làm bằng chứng; chúng không cùng đóng vai trò đặc tả hiện hành.

Đề xuất giữ nguyên file gốc và assets ở vị trí hiện tại trong đợt đầu. Sau khi được cho phép hợp nhất, nội dung được đối chiếu từng phần sang bộ canonical; ghi rõ nguồn, trạng thái và thay đổi. Chỉ sau khi baseline mới được duyệt mới đánh dấu vai trò lịch sử của nguồn được thay thế. Không xóa, di chuyển hay ghi đè Figma/mockup để làm tài liệu trông đồng nhất.

Các mục thiếu dữ kiện có thể ghi `Unknown`/`Proposed` với người quyết định và bước tiếp theo. Không cần chọn công nghệ hoặc điền quyết định sản phẩm giả để đủ một template.

## 2. Cấu trúc dự kiến và chủ sở hữu thông tin

Các tên dưới đây là đường dẫn **dự kiến**, không phải link đến file đã tồn tại. Có thể gộp các mục nhỏ trong cùng file như bảng sau; không tạo một tài liệu cho mỗi requirement hoặc mỗi màn hình.

| Đường dẫn dự kiến | Nơi định nghĩa duy nhất | Nguồn cần đối chiếu |
|---|---|---|
| `README.md` | Giới thiệu, phase, link docs, thứ tự đọc, baseline và blocker, hướng dẫn cập nhật ngắn | README hiện tại; audit; trạng thái thực tế |
| `docs/README.md` | Index có thẩm quyền theo chủ đề và trạng thái | Tất cả nguồn đã kiểm kê |
| `docs/00-governance/working-agreement.md` | Status, ID, trách nhiệm, trình tự thay đổi và quy tắc dùng evidence | Quy tắc nhiệm vụ này và đề xuất dưới đây |
| `docs/00-governance/baselines-and-changes.md` | Baseline register, changelog, change record và approval reference | Version rời rạc; D-log; audit |
| `docs/00-governance/agent-handover.md` | Điểm bắt đầu cho agent, trạng thái/việc được phép; link đến facts có thẩm quyền | Bản handover draft và các trang canonical |
| `docs/01-product/product-brief.md` | Vision, target, vấn đề, giả thuyết, goal/metric và phạm vi ở mức sản phẩm | PRD mục 1–4/10; owner evidence |
| `docs/01-product/research.md` | Kế hoạch, nguồn discovery, findings thực sự và giả thuyết chưa xác thực | Docs02; phần nghiên cứu trong docs01/05 |
| `docs/01-product/naming-and-store.md` | Tên đã chốt, metadata draft, nguồn nghiên cứu store có ngày | Docs05; D-11 |
| `docs/02-requirements/requirements.md` | Định nghĩa FR/NFR/BR, approval/lifecycle/source, exclusions | Docs01; thay đổi đã quyết định; giữ ID |
| `docs/02-requirements/backlog.md` | US/AC, ưu tiên, phụ thuộc, trạng thái và release target | Docs03; chỉ bổ sung thay đổi đã qua quyết định |
| `docs/02-requirements/traceability.csv` | Quan hệ giữa ID, artifact và evidence; không định nghĩa lại yêu cầu | Ma trận audit, UX mapping và case có thật |
| `docs/03-ux-ui/ux-spec.md` | Screen F-*, navigation, interaction/state và link thiết kế hiện hành | Docs07/10; HTML; quyết định chốt về Figma |
| `docs/03-ux-ui/findings-register.md` | Trạng thái xử lý UX-01–12 tách HTML/Figma/Android, kèm evidence | Docs08/09/10 và vấn đề mới được xác nhận |
| `docs/04-architecture/implementation-status.md` | Stack/biên component/data flow **đã có**; phần đề xuất ghi riêng, link ADR | Mã và script đã đọc; không chọn framework thay chủ dự án |
| `docs/04-architecture/content-data.md` | Quy trình nội dung, schema draft/release, PDF-AC, provenance, điều kiện license/duyệt | Docs04; output/bible; FR-17 |
| `docs/05-delivery/roadmap-and-release.md` | Milestone đề xuất, release gates, build/test/release prerequisites và trách nhiệm | Docs06; DoR/DoD trong backlog; thực tế toolchain |
| `docs/06-quality/verification.md` | Test registry, môi trường, coverage, limitations và link evidence immutable | Script/report có thật; không chép AC thành một bộ chuẩn khác |
| `docs/07-feedback/feedback-register.md` | Nguồn góp ý, theme, phân loại PO/người dùng, tác động và CHG link | Chỉ các phản hồi có bằng chứng; không bịa nghiên cứu |
| `docs/decisions/product-decisions.md` | D-01–D-13 và các quyết định mới, nguồn/lý do/supersession | Decision log hiện tại; owner statements |
| `docs/decisions/ADR-*.md` | Quyết định kiến trúc quan trọng khi thực sự được quyết định | Chưa có ADR được phê duyệt; không tạo ADR lựa chọn giả |
| `docs/releases/README.md` và record từng release | Registry release, delta, baseline/evidence/build/migration | Chưa có release được xác minh; không tạo REL-001 giả |
| `design/`, `scripts/`, `output/bible/` hiện tại | Assets, source và evidence; **không phải** nơi duy trì định nghĩa yêu cầu cạnh tranh | Giữ nguyên provenance; generated/source phải được phân biệt |

`design/tokens.json` được đề xuất là nơi định nghĩa giá trị thị giác định lượng hiện hành. Prose chỉ mô tả ý nghĩa và link token. Các khác biệt font/margin chưa có rationale được giữ mở cho tới khi được chọn; không giả định mọi token đang bind tự động vào CSS/Figma.

## 3. Quy tắc trạng thái và nguồn phê duyệt

| Trạng thái | Ý nghĩa |
|---|---|
| Approved | Có xác nhận rõ của chủ dự án cho item hoặc artifact/revision cụ thể; có nguồn và ngày được ghi nhận |
| Proposed | Đề xuất đang chờ quyết định, kể cả đề xuất do AI/đội phát triển đưa ra |
| Draft | Chưa hoàn chỉnh hoặc đang review; không dùng tên file hay câu tự nhận của AI làm bằng chứng approved |
| Superseded | Được thay bởi artifact/decision mới đã được duyệt; ghi ID thay thế và ngày hiệu lực |
| Historical | Giữ làm bằng chứng cho một thời điểm; không có thẩm quyền quy định hành vi hiện hành |
| Unknown | Không đủ nguồn để xác minh trạng thái |

Tách **approval status** khỏi **implementation status**. Ví dụ một yêu cầu có thể `Proposed`, nhưng prototype đã có hành vi tương ứng; điều đó không biến nó thành yêu cầu release đã duyệt. Một item `Approved` vẫn có thể chưa được triển khai hoặc chưa được kiểm chứng.

Implementation status đề xuất: `not-started`, `designed`, `prototype-only`, `implemented`, `verified`, `released`, `blocked`. Muốn dùng `implemented/verified/released` phải có mã/build/test/release tương ứng. Tách riêng HTML, Figma và Android; không gộp thành “đã làm”.

Metadata tối thiểu cho tài liệu: ID hoặc tên ổn định, revision, status, scope, nguồn đầu vào, người/role phụ trách, ngày sửa, baseline reference và quan hệ thay thế nếu có. Approval record cần nêu người xác nhận theo role, revision/item, ngày và nguồn xác nhận; không lưu credential hoặc transcript thừa.

## 4. ID ổn định

- Giữ nguyên **FR-01–17, NFR-01–08, BR-01–13, US-00–11, AC-00.1…AC-11.3, PDF-AC-01–12, F-01–09, UX-01–12, D-01–13, R-01–06, A-01–03, C-01–09**. Không chuẩn hóa thành ba chữ số hay đổi ID khi đổi tiêu đề/file.
- Một ID có đúng một định nghĩa canonical. Việc xuất hiện ở bảng truy vết là tham chiếu, không phải định nghĩa thứ hai. Một item bỏ phạm vi vẫn giữ ID và lý do; không tái dùng cho chức năng khác.
- `UX-*` hiện là **phát hiện đánh giá**, không phải namespace mới cho mọi UX requirement. Nếu cần constraint mới, chọn namespace riêng và ghi vào registry trước khi cấp.
- Chỉ cấp GOAL/PERSONA/TEST/FB/REL/ADR khi có item thực; persona giả thuyết vẫn phải ghi là giả thuyết. Test hiện có có thể được đăng ký dựa trên đúng tên case; registry không biến native coverage còn thiếu thành đã đạt.
- Thay đổi thiết kế mới chưa có FR/US/AC được ghi như change pending. Không tự cấp FR-18/US-12 và gọi đã duyệt.
- `ART-*`, `EVID-*`, `AUD-*` trong hồ sơ audit là định danh của **snapshot này**; không renumber sản phẩm theo chúng. Khi cần registry artifact dài hạn, nhập cùng ID và có mapping rõ, không suy luận lại từ thứ tự tên file.

## 5. Quy trình thay đổi nhẹ

**Proposed change → Impact analysis → PO decision → Document/baseline update → Implementation → Verification → Release record.**

Một change record cần có:

1. Nguồn thật: PO request, FB, BUG, kỹ thuật hoặc quyết định sản phẩm; vấn đề và lý do.
2. Các FR/NFR/BR, US/AC, F/UX, data/ADR, tests và release bị ảnh hưởng; ghi rõ thiếu hoặc không áp dụng.
3. Phương án, tác động offline/privacy/licensing/compatibility và ước lượng khi đã có người chịu trách nhiệm.
4. Quyết định chủ dự án: approved/rejected/deferred; ngày, phạm vi, revision và rationale. Deferred không phải approved.
5. Danh sách tài liệu cập nhật, implementation evidence và kiểm chứng; điều còn mở và target release.

Có thể gộp change nhỏ trong changelog có các trường trên. Không bắt mỗi sửa typo phải có ADR. Sửa kỹ thuật tài liệu không được lén thay nghĩa yêu cầu. Khi nguồn xung đột, giữ cả hai, ghi kết quả phân tích và xin quyết định cho phần sản phẩm.

## 6. Baseline, phiên bản và lịch sử

- Hiện tại: **chưa có baseline được phê duyệt/xác minh**. Các số phiên bản tài liệu, token, prototype và application release là những loại khác nhau.
- Sau hợp nhất: tạo **baseline candidate** với phạm vi, manifest đường dẫn/revision/hash, quyết định được duyệt và open items. Khi có Git, gắn commit thật; không tự tạo commit/tag hay dùng một hash file để giả commit.
- Chủ dự án duyệt riêng candidate cụ thể. Chỉ sau đó mới đổi baseline status thành Approved. Duyệt cấu trúc hoặc prototype không thay thế bước này.
- Mỗi release giữ delta so với baseline trước, requirement/change IDs, build ID/checksum, evidence, known limitations và migration/compatibility. Không sao chép toàn bộ PRD cho version 2/3.
- Revision cũ truy xuất bằng Git và các hồ sơ/source snapshot cần thiết. Khi chưa có Git, manifest/hash giúp phát hiện thay đổi nhưng **không thay thế lịch sử version control**.
- Evidence kiểm thử phải theo run/revision: hash app và test, môi trường/runtime, dữ liệu test, thời gian, result/limitations. Báo cáo mới không được ghi đè evidence đã dùng để duyệt baseline/release.
- Requirements/decisions bị thay thế giữ ID, trạng thái, lý do và link đến item thay thế; không xóa dấu vết. Báo cáo v0.1/v0.2 hiện thiếu snapshot được đánh dấu unavailable, không dựng lại “bằng chứng cũ”.

## 7. Truy vết hai chiều

Ma trận canonical chỉ giữ quan hệ, ví dụ các cột: goal, research/evidence/assumption, requirement, US/AC, screen/flow, component/ADR, test case/run, release, relationship basis và coverage state.

Từ requirement phải tìm được thiết kế, mã và evidence; từ một screen/component/test phải quay về yêu cầu hoặc change có nguồn. Quan hệ suy luận phải ghi `inferred/unverified` cho tới review. Đừng để một ô trống có thể bị hiểu là “đã đủ”. Các giá trị tối thiểu: `MISSING`, `NOT_APPLICABLE`, `UNVERIFIED`, `BLOCKED`.

Góp ý sau phát hành: FB → theme/source evidence → change → impacted IDs → quyết định → code/tests → release. Nhiều FB có thể gộp vào một change; giữ nguồn của từng FB. Phản hồi của PO không được ghi thành kết quả nghiên cứu người dùng cuối.

## 8. Hợp nhất sau cổng duyệt

1. Chốt phạm vi được phép và xử lý/giữ mở các cổng G1–G5 trong báo cáo.
2. Chụp hash nguồn, xác nhận Git và tạo mapping nguồn → nơi canonical → lý do chuyển/tách/giữ. Chưa di chuyển asset.
3. Hợp nhất phần facts đã có, giữ nguyên ID và chỉ một nơi định nghĩa. Chỗ mâu thuẫn chưa có quyết định ghi mở, không âm thầm chọn một nguồn.
4. Thêm metadata, index, change/decision/baseline register và handover; docs gốc được giữ vai trò evidence theo trạng thái đã thống nhất.
5. Kiểm tra link, ID, nguồn/status, traceability, evidence và khả năng đọc độc lập với công cụ AI. Không sửa code/app/dependency trong đợt docs.
6. Trình báo cáo cuối và **xin phê duyệt baseline candidate riêng**. Nếu còn blocker không được chấp nhận, baseline giữ Draft/Blocked, không “freeze” vì đã viết xong.

Đây là phương án tổ chức cần chủ dự án xem xét. Chưa có quyết định rằng mọi file, workflow hay namespace mới trong đề xuất đã được chấp nhận.
