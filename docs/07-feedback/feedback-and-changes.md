# Góp ý, quyết định thay đổi và vòng phản hồi

Revision tài liệu: **1.1.0**, cập nhật bằng chứng foundation ngày **26/10/2026**; hợp nhất ban đầu 25/10/2026. Baseline yêu cầu giữ **NL-REQ-1.1**; xem [baseline](../00-governance/baseline.md) để biết phạm vi và trạng thái phê duyệt.

Tài liệu này là nơi quản lý nguồn góp ý, phân loại, liên kết thay đổi và bằng chứng xử lý. Yêu cầu chức năng thuộc [đặc tả sản phẩm](../01-product/product-specification.md); hành vi form/footer thuộc [đặc tả UX/UI](../03-ux-ui/ux-specification.md). Quyết định sản phẩm chỉ định nghĩa tại [nghiên cứu và quyết định](../01-product/research-and-decisions.md); quy trình phê duyệt và baseline thuộc [change control](../00-governance/change-control.md). Không dùng một dòng “đã xử lý góp ý” để thay kết quả kiểm thử hoặc phê duyệt release.

## 1. Mục đích và giới hạn bằng chứng

Ngôi lời cần thu nhận phản hồi để cải thiện bản MVP đơn giản trước khi mở rộng tính năng. Phản hồi có thể đến từ chủ dự án, người dùng thử, người dùng sau phát hành, kiểm thử hoặc đánh giá chuyên gia. Các nguồn này có ý nghĩa khác nhau:

| Loại nguồn | Cách ghi nhận | Không được suy diễn |
|---|---|---|
| Yêu cầu chủ dự án | Nguồn, nội dung, phạm vi quyết định và liên kết D-/change | Không gọi là kết quả phỏng vấn người dùng cuối |
| Quan sát người dùng thử | Nhiệm vụ, bối cảnh, ngày, hành vi quan sát và giới hạn mẫu | Không biến ý kiến của một người thành kết quả thị trường |
| Góp ý do người dùng tự gửi | Nội dung người gửi, loại, thông tin liên hệ tự nguyện và trạng thái xử lý | Không coi mô tả của người gửi là defect đã tái hiện |
| Đánh giá chuyên gia UX | Finding UX-*, bằng chứng, tác động và cách kiểm chứng | Không coi là usability test hoặc số liệu retention |
| Lỗi kỹ thuật / kết quả test | Bước tái hiện, artifact/build, expected/actual và evidence | Không đánh dấu native lỗi chỉ từ một khác biệt mockup |

Hiện chưa có bộ dữ liệu góp ý thực từ người dùng cuối, biên bản usability test hoặc service tiếp nhận đang vận hành được xác minh trong workspace. Các bản ghi dưới đây là yêu cầu chủ dự án truy cập được và lịch sử thiết kế đã có. Không tạo người dùng, số lượt gửi, quote, mức hài lòng hoặc theme định lượng giả.

## 2. Phạm vi Góp ý trong MVP

**FR-18 là yêu cầu MVP gửi góp ý thật**, gắn US-12 và AC-12.1–12.6; không được thay bằng một trang xem trước rồi đánh dấu hoàn thành. **FR-19** gắn US-13 và AC-13.1–13.4, quy định câu Kinh Thánh ngẫu nhiên ở footer Cài đặt. Hai yêu cầu được truy vết tại [ma trận](../02-requirements/traceability.csv).

Prototype HTML v0.3 chỉ minh họa F-09/UF-06: kiểm tra form, giữ draft trong phiên và mở bản xem trước có dòng **“Bản mẫu: góp ý chưa được gửi.”** Chưa có endpoint, hộp thư tiếp nhận, hệ thống ticket hay tác vụ gửi nền. Email/nội dung góp ý chỉ ở bộ nhớ phiên và không được gửi đi bởi luồng này. Reload làm mất draft; đây là giới hạn prototype được ghi nhận, không phải một chính sách lưu production đã triển khai.

Bản Android debug hiện hành `0.2.0-full` có form, validation và draft trong phiên UI; nút gửi báo rõ **chưa cấu hình nơi tiếp nhận, nội dung chưa được gửi**. Chưa có transport hoặc queue tự gửi nền. Source `ui/Sheets.kt` và `ui/BibleApp.kt` có các phần này; không suy rằng đã kiểm đủ luồng form từ sự hiện diện của entry Góp ý. Xem [báo cáo Android](../06-quality/android-foundation.md). Bản sample trước được giữ ở [archive](../../reports/history/android-0.1.0-sample.manifest.json).

Bản Android MVP cần nơi nhận được cấu hình, trạng thái gửi/lỗi/thử lại và xác nhận từ hệ thống tiếp nhận. Chưa chốt dịch vụ không làm mất nghĩa “gửi thật” của FR-18; đó là việc kỹ thuật/vận hành cần giải quyết trước nghiệm thu. Hành vi form hiện tại, địa chỉ lỗi, nút và semantics được định nghĩa một lần tại [UX F-09 / UF-06](../03-ux-ui/ux-specification.md); không duy trì một copy quy tắc validation ở đây.

## 3. Register nguồn góp ý đã có

FB-* dưới đây là định danh nguồn, không đổi ID của UX findings hoặc requirements. FB-001/002 được ghi từ hồ sơ thiết kế ngày 25/10/2026; FB-003 là chỉ đạo trực tiếp ngày 26/10/2026. Không suy ra giờ/timestamp của tin nhắn khi không có bản xuất tương ứng. Nội dung được tóm tắt theo ý nghĩa, không chứa dữ liệu xác thực hoặc transcript thừa.

| ID | Nguồn và nội dung | Evidence bảo toàn | Xử lý / trạng thái thực tế |
|---|---|---|---|
| FB-001 | Chủ dự án yêu cầu designer sửa theo báo cáo UI/UX chi tiết | [Báo cáo UX gốc](../history/pre-baseline-1.0/files/docs/08-danh-gia-ux-va-do-phu-requirements.md), [bản sửa v0.2](../history/pre-baseline-1.0/files/docs/09-cap-nhat-thiet-ke-sau-ux-review.md) | CHG-001; các sửa HTML có evidence, native Figma còn mở. Đây không phải phản hồi của người dùng cuối |
| FB-002 | Chủ dự án yêu cầu bỏ Nguồn Kinh Thánh trong Cài đặt, thêm Góp ý, footer một câu ngẫu nhiên kèm địa chỉ và bỏ dòng trạng thái ở hộp câu | [Thay đổi v0.3 gốc](../history/pre-baseline-1.0/files/docs/10-cai-dat-gop-y-va-cau-kinh.md), [audit nguồn quyết định](../audits/2026-10-25/audit-report.md) | CHG-002/003; quyết định D-14/D-15. UI HTML và Android foundation đã có, native smoke-test Cài đặt/footer đạt; gửi góp ý thật và đầy đủ AC chưa nghiệm thu |
| FB-003 | Chủ dự án chỉ đạo “Cập nhật dữ liệu bộ kinh thánh đầy đủ không dùng dữ liệu mẫu” trong phase coding | Chỉ đạo trực tiếp 26/10/2026; diễn giải triển khai và nguồn được ghi tại [ADR-004](../decisions/ADR-004-full-pdf-content.md) | CHG-004; cho phép tích hợp toàn bộ dữ liệu PDF vào bản phát triển. Không phải phê duyệt hiệu đính, license hoặc phát hành |

Không có bằng chứng để gộp các bản ghi này thành “người dùng thích giao diện mới”. Nếu có phản hồi về thiết kế sau này, tạo bản ghi mới có nguồn, không sửa nội dung FB cũ để phù hợp kết quả mong muốn.

## 4. Register thay đổi và lý do

CHG-* giữ ý nghĩa ổn định qua phiên bản. Tóm tắt dưới đây liên kết đến định nghĩa FR/US/AC/UX, không chép lại toàn bộ tiêu chí hoặc coi mọi liên kết là bằng chứng đã đạt.

| Change | Lý do và nguồn | Phạm vi ảnh hưởng | Trạng thái / bằng chứng |
|---|---|---|---|
| CHG-001 — sửa UX prototype | FB-001; sửa độ tin cậy lưu, khả năng đọc/khám phá hành động, tìm kiếm và preview | UX-01–12; FR-03,05,07–10,15; F-01–08; luồng đọc/tìm/lưu/hiển thị; phần layout Figma | HTML có transaction/error/retry, query preservation, paragraph semantics và responsive preview; [register UX](../03-ux-ui/ux-specification.md) ghi từng finding. Figma sizing/native sync chưa hoàn tất. Lịch sử v0.2 giữ claim 20+4/hash cũ, report snapshot tương ứng chưa được tìm thấy |
| CHG-002 — Cài đặt, Góp ý và footer | FB-002; đưa kênh cải tiến vào app và thu gọn các thông tin nguồn trong luồng được chỉ định | D-14/D-15; FR-02,15,18,19; US-12/13, AC-12.1–12.6/13.1–13.4; F-01/08/09, UF-06/07; privacy/integration và tests | HTML v0.3 có UI/preview; các nhóm TEST-P-003,017–022 hỗ trợ kiểm chứng hành vi mẫu. Góp ý thật, attribution bắt buộc, dữ liệu release và Android chưa nghiệm thu |
| CHG-003 — triển khai nền tảng Android | Chỉ đạo trực tiếp của chủ dự án “Tiến hành viết code ứng dụng”, sau đó cho phép cài Android SDK/build; thực hiện phạm vi NL-REQ-1.0, không thêm tính năng | US-01–08/12/13 một phần; F-01–09; `core`, `app`, storage, fixture debug, build/tests; [ADR-001](../decisions/ADR-001-native-android-foundation.md), [ADR-002](../decisions/ADR-002-local-personal-state.md), [ADR-003](../decisions/ADR-003-debug-content-boundary.md) | Lịch sử foundation 0.1.0-sample: 25 JVM + 12 fixture + 9 instrumentation đạt, bảo toàn tại [manifest archive](../../reports/history/android-0.1.0-sample.manifest.json). Stack là quyết định kỹ thuật trong nhiệm vụ được giao, không phải phê duyệt riêng của PO cho từng thư viện. Phần giới hạn 4 chương đã được CHG-004/ADR-004 thay thế; điều kiện nghiệm thu/quyền/gửi góp ý thật còn mở |
| CHG-004 — tích hợp dữ liệu PDF đầy đủ | FB-003; chủ dự án yêu cầu bỏ nội dung mẫu để đọc toàn bộ bộ Kinh Thánh đã cung cấp | FR-03/04/06/07/08/17/19; US-00/01/02/04/05/13; reader/picker/search/footer, loader/schema nhãn gộp, edition và test; [ADR-004](../decisions/ADR-004-full-pdf-content.md) | Android 0.2.0-full có 66 sách/1.189 chương/31.082 đơn vị, 4 nhãn gộp và 15 nhãn thiếu giữ theo nguồn. Build thành công, **31 JVM + 31 Python + 13 Android/API35/máy bay = 75 test đạt**, lint 0 lỗi/6 cảnh báo, theo [QA](../06-quality/android-foundation.md). Giữ cả [run full đầu có lỗi test isolation](../../reports/history/android-0.2.0-full-run1-failed.manifest.json), sau đó đã sửa isolation/chạy lại đạt. Tiêu đề/chú dẫn còn lẫn văn bản câu, FR-04/FR-08/BR-04 chưa đóng. Đây là tích hợp nội bộ được giao, không phải license/release approval |

Quyết định D-14 xử lý việc bỏ entry/dòng UI mà vẫn giữ trách nhiệm metadata/quyền; D-15 quy định Góp ý/footer. D-16 xác định Android là nền tảng phát triển hiện tại; D-17 xác lập phạm vi baseline yêu cầu cuối. Nguồn/lý do/trạng thái của các quyết định này chỉ quản lý tại [decision log có thẩm quyền](../01-product/research-and-decisions.md), không được tự sửa từ bảng thay đổi này.

Các sửa layout/typo nhỏ không nhất thiết tạo CHG mới nếu không đổi nghĩa; vẫn cần ghi vào lịch sử thay đổi phù hợp. Thay đổi tác động phạm vi, dữ liệu, quyền, privacy, trải nghiệm hoặc tiêu chí nghiệm thu phải có impact analysis và quyết định theo change control.

## 5. Tiếp nhận, đánh giá và khép vòng

Một góp ý mới được đăng ký bằng ID FB tiếp theo, loại nguồn, ngày nhận hoặc `Unknown`, nội dung tối thiểu cần thiết, evidence và người/role phụ trách. Trước khi đưa vào backlog cần phân biệt yêu cầu mới, vấn đề sử dụng, defect có thể tái hiện, lỗi nội dung và câu hỏi hỗ trợ. Phản hồi trùng có thể liên kết chung một theme/change nhưng giữ nguồn của từng FB.

| Bước xử lý | Đầu ra cần có |
|---|---|
| Ghi nhận | FB ID, nguồn thật, nội dung/evidence, trạng thái `received`; không đặt tên cá nhân khi không cần |
| Sàng lọc | Phân loại, phạm vi/build liên quan, trùng hay mới; thiếu dữ kiện ghi `needs-information`, không tự bổ sung lời người dùng |
| Kiểm tra | Với defect: expected/actual, bước tái hiện, môi trường và evidence; với UX: tác vụ/bối cảnh; với chính văn: địa chỉ và nguồn cần biên tập |
| Phân tích ảnh hưởng | CHG liên kết FR/NFR/BR, US/AC, F/UX, component/ADR, TEST và release dự kiến; quan hệ còn thiếu ghi rõ |
| Quyết định | PO chấp nhận, từ chối hoặc hoãn với lý do và phạm vi; developer không chuyển góp ý thành yêu cầu release chỉ vì đã thử làm prototype |
| Triển khai / kiểm chứng | Mã/build và test thực, mức đáp ứng và giới hạn; `implemented` không đồng nghĩa `verified` hoặc `released` |
| Phát hành / phản hồi | REL/build, release note, known limitations và trạng thái nguồn. Chỉ thông báo cho người gửi qua kênh được phép; không hứa thời hạn hỗ trợ chưa có owner |

Chuỗi truy vết là **FB → theme/CHG → quyết định → FR/US/AC → F/UX/component → TEST/evidence → REL**. Chiều ngược từ release hoặc test phải tìm lại được lý do thay đổi và nguồn phản hồi. Nếu không triển khai, lưu quyết định `rejected`/`deferred` và lý do thay vì xóa FB. Khi một change được phát hành, đo/quan sát tác động theo kế hoạch nghiên cứu; không tự coi không còn góp ý là người dùng hài lòng.

Các nhãn trạng thái trong register là trạng thái xử lý tài liệu/vận hành, không chứng minh một hệ thống ticket hay automation đã được xây. Việc thực hiện gửi thông báo thực tới người khác cần đúng kênh, quyền và phạm vi đã được cho phép; task tài liệu không tự gửi thông báo.

## 6. Dữ liệu và vận hành cần chốt trước gửi thật

Chủ dự án chịu trách nhiệm quyết định phạm vi tiếp nhận và người/role xử lý; người phụ trách kỹ thuật đề xuất tích hợp và bằng chứng an toàn/độ tin cậy. Các mục dưới đây đang mở về triển khai; không tự chọn vendor hoặc tạo backend trong task tài liệu.

| Chủ đề | Hiện đã biết | Quyết định / bằng chứng còn cần |
|---|---|---|
| Nơi nhận | Chưa có service/địa chỉ nhận được cấu hình trong mã hiện có | Endpoint/hộp thư/ticket, quyền truy cập và người chịu trách nhiệm |
| Xác nhận gửi | Prototype chỉ xem trước; Android foundation báo chưa cấu hình/chưa gửi; MVP phải nhận xác nhận thật theo FR-18 | Định nghĩa hệ thống đã tiếp nhận, xử lý timeout/response lỗi và ngăn bản gửi lặp |
| Offline và thử lại | Giữ nội dung trong phiên, báo lỗi và cho thử lại chủ động; MVP không có queue tự gửi nền | Cách hiển thị lỗi/timeout/chống gửi lặp; tự gửi nền hoặc khôi phục sau đóng app là change tương lai |
| Nội dung và email | Nội dung/email do người gửi nhập, email bắt buộc khi gửi theo D-24; không lấy tự động từ tài khoản/hệ điều hành | Cách lưu, truy cập, thời hạn xóa và hỗ trợ yêu cầu xóa/liên hệ |
| Draft | MVP giữ khi đóng/mở form trong cùng phiên; HTML dùng bộ nhớ, Android foundation dùng UI saved state, không ghi vào personal-state file theo ADR-002 | Kiểm thử lifecycle phiên native và thông báo đúng giới hạn; lưu dài hạn/khôi phục sau kill không phải cam kết MVP |
| Log / dữ liệu kèm | Không tự gửi tham chiếu đang đọc, lịch sử, note, screenshot hoặc log | Nếu cần báo lỗi có dữ liệu kèm, phải mô tả và cho người dùng chủ động kiểm tra; không thêm analytics mặc định |
| Lỗi chính văn | Cần địa chỉ và đối chiếu nguồn; không sửa corpus bằng nội dung góp ý chưa duyệt | Owner biên tập, quy trình xác minh/duyệt gói, mapping và regression nội dung |
| Hỗ trợ | Chưa có SLA, nhóm vận hành hoặc công cụ được xác minh | Triage/cadence, trách nhiệm và cách phản hồi khi có email tự nguyện |

Góp ý có thể chứa thông tin tự do ngoài nhu cầu sản phẩm. Tài liệu công khai và repository chỉ lưu phần đã giảm dữ liệu, evidence cần thiết và ID; không commit email người gửi, credentials, nội dung riêng tư hoặc bản chụp thừa. Chính sách privacy production phải phản ánh service và cấu hình backup thực tế, không dùng nguyên tuyên bố của prototype làm cam kết vận hành.

## 7. Bằng chứng kiểm chứng hiện có và điều chưa đạt

[Report chính](../../design/prototype-qa.json) ghi các hành vi mẫu: bỏ source entry/thêm Góp ý, footer đúng nguyên văn/địa chỉ và ổn định trong phiên, chọn ngẫu nhiên qua các phiên, validation/draft, xem trước trung thực và nút gửi dùng được trên màn hẹp. Registry tại [verification](../06-quality/verification.md) định danh các case này là TEST-P-017–022. TEST-P-003 cũng kiểm tra hộp câu đã bỏ dòng metadata mà vẫn lưu/mở lại được.

Hai report [chính](../../design/prototype-qa.json) và [lỗi lưu](../../design/prototype-failure-qa.json) ghi 25+4 nhóm đạt với SHA-256 HTML `c8a2240f70c77e93929faa6b3452b10f8e79e6c796a71030a91dc513a985299c`. Đây là evidence browser đã có; không chạy lại hoặc tạo test results mới khi viết tài liệu. Hình [form](../../design/screens/09-feedback.png), [xem trước](../../design/screens/10-feedback-preview.png) và [footer](../../design/screens/11-settings-footer-live.png) bổ trợ kiểm tra composition, không thay test backend/native.

[Archive Android sample](../../reports/history/android-0.1.0-sample.manifest.json) giữ bằng chứng footer/địa chỉ và Cài đặt có Góp ý, không có Nguồn Kinh Thánh trên build cũ. Không dùng report hiện hành làm chứng cứ cho run sample. [Báo cáo Android hiện hành](../06-quality/android-foundation.md) quản lý kết quả đúng version `0.2.0-full`; footer nay lấy từ toàn bộ gói PDF, giữ nguyên nhãn gộp. Việc có đủ chương và có code/test thành phần không chứng minh gửi thật, đủ luồng form, font hệ thống 200% hoặc corpus đã được duyệt.

Chưa có bằng chứng service nhận góp ý thật, mất mạng/khôi phục/gửi lặp trên Android, retention/xóa dữ liệu phía nhận, phản hồi hỗ trợ, hoặc chính văn production cho footer đã duyệt. Không đóng FR-18/19 ở mức release chỉ vì phần UI đang có; giữ các liên kết thiếu/blocked rõ trong ma trận và điều kiện phát hành.

## 8. Duy trì cho các phiên bản sau

Không sao chép toàn bộ đặc tả theo mỗi đợt góp ý. Một change cho v2/v3 giữ nguồn FB, delta và ảnh hưởng; FR/US/AC/UX đã có giữ ID khi đổi tiêu đề hoặc vị trí file. Nếu thay thế hành vi, ghi quyết định và quan hệ superseded; không sửa báo cáo lịch sử thành kết quả của bản mới. Evidence test phải gắn artifact/build, hash, môi trường và run cụ thể, được giữ nguyên khi dùng để duyệt baseline/release.

Các hướng audio, giọng nói, habits, ghi chú hoặc nhiều bản dịch chỉ được đưa vào release sau khi có nguồn nhu cầu, đánh giá ảnh hưởng và quyết định PO; không tự xếp ưu tiên từ số lần được nhắc trong chat. Một góp ý đã nhận có thể chưa được triển khai, và một thay đổi đã được prototype có thể chưa được phát hành. Register phải giữ rõ sự khác biệt đó để agent hoặc đội tiếp theo làm việc từ hồ sơ dự án thay vì trí nhớ hội thoại.

## 9. Phản hồi sau cài APK — FB-004 / CHG-005

FB-004: PO thử trên thiết bị thật và yêu cầu ngày26/10 đổi nhãn cài/launcher, sửa spacing KhảiHuyền1:7 và rà corpus, thay copy Về Ngôi lời/footer cadence, khôi phục tap câu/helper, đánh giá picker, highlight vàng/đậm, bỏ nút xóa ô tìm; hỏi ý nghĩa Bản nội bộ và giải pháp Góp ý. Đây là phản hồi PO, không bịa nghiên cứu người dùng cuối.

CHG-005 được yêu cầu trực tiếp: D-18 cập nhật baseline NL-REQ-1.1, FR-08/19/BR-04, giữ IDs cũ, sửa AC-05.5/13.3 và thêm AC-01.6/02.5/05.7/06.4/08.4; UX F-01/02/03/08, core/app/content/tests/evidence. Bản cũ1.0.1+code0.2 được giữ trong snapshot. Khoảng trắng áp ledger theo ADR-005; nguyên bản không bị ghi đè.

Yêu cầu nêu giải pháp Góp ý đã có [đề xuất vận hành/API](feedback-service-proposal.md), status Proposed; chưa chọn dịch vụ/tài khoản/người nhận/retention, chưa deploy hoặc hoàn thành FR-18. Không hạ AC gửi thật thành mở mail app hoặc báo thành công giả.

## 10. Chốt hộp thư — FB-005 / CHG-006

PO duyệt form hiện có, muốn gửi ở trong app và cung cấp **anhtt.coder@gmail.com**, chưa có hosting/API/email service. Người vận hành tự xem mail/tổng hợp lỗi, không yêu cầu dashboard/ticket. D-19 ghi quyết định; FR-18/US-12/AC giữ nguyên ý nghĩa gửi thật.

CHG-006 chuẩn bị Android FeedbackSession/FeedbackHttpGateway/UI trạng thái và Apps Script MailApp theo [ADR-006](../decisions/ADR-006-feedback-email-apps-script.md). Chỉ thêm quyền INTERNET để gửi sau thao tác người dùng; đọc/tìm/lưu không phụ thuộc mạng. Không nhúng mật khẩu/token. Giữ nguyên các trường form, có chống double submit, receipt khớp UUID, giữ draft khi lỗi và retry cùng mã.

Người nhận đã chốt; Google account vận hành/OAuth/URLexec chưa có, retention hộp thư trước release cần PO chọn. Code backend và [hướng dẫn kích hoạt](../../backend/feedback-apps-script/README.md) có sẵn; chưa deploy hoặc gửi thư thật. API giới hạn20gửi mới/ngày và metadata chống trùng24giờ là cấu hình kỹ thuật ban đầu, không phải bảo đảm chống spam/exactly-once. TEST-A-011 chưa đạt end-to-end email.

## 11. CHG-007 — thay đổi hiển thị và rà toàn corpus

Nguồn: PO26/10/2026 yêu cầu tóm tắt/Note ở Dân số ký1 in đậm và rà toàn dữ liệu; số câu lớn hơn1size/đậm; dropdown vào tìm sách; icon Bible. D-20 chốt hành vi, thay entry chương của D-18. Tác động: AC-01.3/01.6/02.5/07.1, F-01/02, BibleSection/loader/reader/picker, font evidence/generator/assets/icon và testsource. Scope sản phẩm FR không mở rộng; IDs giữ nguyên. Không gửi mail, cập nhật Figma hoặc build APK trong đợt này. [Evidence và việc còn chờ](../06-quality/pending-source-changes.md); chưa release hoặc nghiệm thu thiết bị.

PO cũng cung cấp URLexec cho Góp ý, đã lưu cấu hình công khai tại app/feedback.properties; GET health trước đó trả trang lỗi “Không tìm thấy hàm tập lệnh: doGet”, xem reports/feedback/endpoint-health.json. Không gửi mail thật; cần người vận hành sửa/cập nhật deployment trước kiểm thử end-to-end. Không diễn giải URL có sẵn là dịch vụ hoạt động.

## 12. CHG-008 — cố định version phát triển

PO26/10/2026 hỏi ý nghĩa0.x.0, yêu cầu version phát triển không thay đổi đến khi publish Google Play thành công và bản publish bắt đầu thấp nhất theo quy định. D-21 ghi nguồn; [version policy](../05-delivery/versioning-policy.md) phân biệt versionName/versionCode, giá trị debug cố định0.1.0-dev/code5 và store mục tiêu1.0.0/code1 nếu chưa dùng trên Console. Default Gradle đã sửa, thêm overrides có kiểm tra số nguyên dương; không đổi dependencies/FR/US/AC/content/UI. Không hạ code debug về1, không thay APK/evidence0.4.0. Chưa chạy Gradle/Android build hoặc upload theo yêu cầu chưa build. Revision docs1.1.2 được giữ trong snapshot158files trước thay đổi; nguồn/config hiện tại vẫn pending. Không tự tăng app version khi đổi docs/content.

## 13. CHG-009 — chi tiết prototype và build APK

PO cho phép build APK mới rồi bổ sung thanh Chương N ở giữa, picker ba bước, X/gợi ý tìm kiếm và Aa theo prototype. D-22 thay D-18 về X; giữ FR/US/AC IDs, sửa FR-08/AC-02.2/02.5/05.5/07.1 và UX F-01/02/03/06. Không thêm lịch sử tìm kiếm/network suggestions. Các chips gọi ChangeQuery dùng cùng engine. Version vẫn0.1.0-dev/code5 theo D-21. Sửa import Properties trong Gradle vì java DSL che package java.util gây lỗi biên dịch cấu hình trước; không đổi dependency/service. Chỉ mở build debug nội bộ, không mở gate phát hành/quyền corpus hoặc gửi mail thật. Xem hồ sơ build mới được liên kết từ handover/verification, không sửa report0.4.0.

## 14. CHG-010 — phản hồi tìm kiếm / D-23

PO duyệt66mã, yêu cầu nhãn tên kèm mã ở mọi chỗ, Enter/check lưu3lịch sử gần nhất trên máy, đồng ý lưu khi mở kết quả/chọn lại. Quyết định mới nhất giữ whole-token AND và chỉ ưu tiên cụm liền nhau, thay đề xuất lọc exact phrase ở lượt hỏi trước. FR-08/BR-05, AC-02.4/05.4/05.5 và UX thay; FR/US/AC IDs giữ. Catalogue canonical ở book-abbreviations.csv; implementation BookLabels. Source-map/corpus/APK đã giao không đổi.

Ảnh hưởng kỹ thuật: alias/label, ranking dùng cached normalized text, SearchHistory≤3, PersonalStateStore schema1 additive optional field, ViewModel serialized atomic saves, IME/history UI và delete copy. ADR-008 ghi storage/privacy. Không build app/APK hoặc chạy native trong task này. JVM core test và docs checks được ghi riêng tại search-enhancements.md; Android test source cập nhật nhưng NOT_RUN, không áp30PASS của APK cũ lên code mới.

## 15. CHG-011 — email bắt buộc, gửi lỗi và helper

Nguồn PO D-24: báo lỗi sau nhập form, email bắt buộc, helper phải theo prototype. Thay FR-18/AC-12.1/12.2 và UX F-09, giữ IDs. UI/core/backend yêu cầu email; gateway giữ draft khi nonJSON/disabled/busy và không giả receipt. F-01/AC-06.4 thêm khung/icon/X/ẩn sau lưu và persist theo prototype ngoài repo đã kiểm, giữ copy. PersonalState schema1 optional boolean theo ADR-002, không đổi corpus hoặc bản APK đã giao.

GET ngoài sandbox ban đầu URLError; GET network kiểm lại HTTP200/nonJSON/missingdoGet. Đây là chứng cứ health/deployment không đúng contract, không phải POST/live email test. Cần chủ tài khoản paste Code.gs và cập nhật version của đúng deployment; agent chưa có quyền/session editor. Không gửi thư hoặc deploy ngoài. [Local evidence](../06-quality/feedback-required-email.md) ghi59JVM/13backendmocks, Android NOT_RUN.

## 16. CHG-012 — bảng màu sáng / D-25

PO yêu cầu giao diện sáng giống prototype, cộng dồn D-23/D-24 chưa build. Inspect CSS và Theme.kt: các màu nền/chữ/xanh gốc đã khớp, component Surface/default Material3 có thể khác. Sửa light roles và mapping fields/list/nav/chip/sheet/hint/picker; giữ DarkColorScheme nguyên byte đoạn khai báo và highlight vàng/đậm theo FR-08.24static role comparisons PASS, không có screenshot native mới. Không sửa originaldesign/Figma/HTML/tokens, corpus hoặc dependencies; không tăng app version/build APK. [Evidence](../06-quality/light-palette.md).

## Thực thi build sau CHG-010–012

PO yêu cầu build APK; nay D-23–D-25 có artifact riêng0.1.0-dev/code5 và report run02. Thay trạng thái chờ build trước đó, không đổi ID/phạm vi. Test harness thêm kiểm cap3 sau IME và sửa quan sát file trong test: đợi ViewModel publish hậu commit trước disk read. Run01failed và source trước sửa được giữ; không ghi đè thành PASS. Thời gian instrumentation cho cả suite tăng600s và harness đóng băng source hashes trước run, từ chối PASS nếu source đổi giữa run. Đây là sửa kiểm chứng, không đổi app logic/features. Không deploy/email/publish.

## CHG-013 — Chuẩn bị Google Play và bỏ form góp ý

Nguồn: PO giao chuẩn bị policy/listing/release và trả lời bỏ form trong task29/10/2026; D-26/D-27. Trạng thái: thay đổi phạm vi được PO yêu cầu, policy/listing vẫn draft; không phải duyệt quyền nội dung hoặc release.

Trước: F-09 thu email/message, SubmitFeedback → Gateway → Apps Script; sau: static contact-only, exact copy PO, không input/mailto/send; bỏ INTERNET/endpoint trong ứng dụng. Transport cũ chuyển ra androidTest để giữ kiểm tra mock lịch sử; Code.gs/backend chưa thay trên Google. Không đổi chính văn/edition/checksum hoặc dữ liệu đọc cá nhân. Snapshotdocs1.1.8 giữ nguồn trước sửa.

Tác động: FR-18, BR-09/12, US-12, AC-12.1–12.6, F-09/UF-06; privacy/Data safety cần đánh giá lại. Evidence và limitations ở [hồ sơ chuẩn bị](../releases/1.0.0/README.md). Mãtest cũ giữ report lịch sử; native contact-only có case mới, không ghi đè kết quảform cũ. PublicAAB/rights/retentionmail/Console/in-app policyURL còn mở.

## CHG-014 — Release assets và content contract

Nguồn D-28: yêu cầu PO29/10 đưaJSON vào release và đồng bộ loader. Trước: debug-only assets, loader cứngfalse/unreviewed và preReleaseBuild bị chặn vô điều kiện. Sau: release có manifestpurpose riêng và JSONnguyênbyte; core contract kiểmvariant/hash/schema/source/edition, Gradle verifyReleaseContent kiểm bản sao với canonical. Unreviewed/rights status giữ nguyên; local build được phép, signingupload/Console/public approval vẫn riêng.

Tác động FR-01/02/04/16/17, BR-02/04/07/08, content pipeline, build/release và verification. Không thay scope đọc, sourcePDF, edition/reference hay dữ liệu cá nhân. [ADR-010](../decisions/ADR-010-release-content-packaging.md), [evidence/handover](../06-quality/release-content-packaging.md). Docs1.1.9/source trước sửa được snapshot300files. Không ghi đè reportdebug/mail/audit đã giao.

## CHG-015 — Chuẩn bị ký upload và xác nhận Console Personal

Nguồn D-29: PO yêu cầu thực hiện bước4; xác minh/listing/App content hoàn tất theo lời PO. Ảnh hưởng delivery/signing, release1.0.0 và handover; không đổi FR/NFR/US/AC hoặc corpus. Cấu hình upload keystore ngoài repo, biến môi trường và prompt mật khẩu local; không dùng khóa debug thay upload. ADR-011 ghi lựa chọn kỹ thuật. Không tự tạo khóa, thêm donate, upload hoặc publish. Kiểm build/lint và kiểm từ chối bundle unsigned có evidence tại [báo cáo chuẩn bị](../../reports/releases/20261029-upload-preparation/summary.json); signed build/Console/URLpolicy/thiết bị thật chưa xác minh.

CHG-015 tiếp tục: URLpolicy do PO cung cấp được thêm trong Dữ liệu cá nhân, trình duyệt ngoài, không thêm INTERNET. [Báo cáo](../../reports/releases/20261029-policy-link/summary.json) tách compile/lint khỏi device tests chưa chạy. Không thay thông tin quyền PDF hoặc public policy thành approved.

CHG-015 tiếp tục — policy: xác nhận trực tiếp PO về retention12tháng và ngày29/10/2026. Cập nhật policy/readiness/localHTML; không đổi app/dependency/corpus, không sửa website hoặc publish. Kiểm docs theo report riêng, không lấy đây làm nghiệm thu AAB ký.
