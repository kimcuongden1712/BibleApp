# Nền tảng và lộ trình MVP

Thuộc baseline sản phẩm **NL-REQ-1.1**, ngày 25/10/2026; hiện trạng delivery cập nhật **26/10/2026**. **Android là nền tảng đầu tiên đã chọn** theo chỉ đạo hiện tại của chủ sản phẩm; iOS để giai đoạn sau. Tên chính thức: **Ngôi lời: Bible Kinh Thánh**.

Phạm vi chuẩn ở [sản phẩm](../01-product/product-specification.md), công việc và tiêu chí ở [backlog](../02-requirements/backlog.md), hiện trạng kỹ thuật ở [đặc tả kỹ thuật](../04-architecture/technical-specification.md). Lộ trình không tự thêm chức năng vào MVP hoặc thay tiêu chí nghiệm thu.

## 1. Các phiên bản và trạng thái cần phân biệt

| Nhãn | Ý nghĩa | Trạng thái |
|---|---|---|
| `NL-REQ-1.1` | Baseline hiện hành, kế thừa1.0 và delta D-18 | Phạm vi sản phẩm đã được chủ sản phẩm chốt; quyết định kỹ thuật còn mở được ghi riêng |
| Prototype `0.3.0` | Bản HTML để review luồng/UX | Đã có; bộ dữ liệu 4 chương, 113 câu mẫu chưa được duyệt |
| Parser `0.1.1`, schema draft `0.1` | Công cụ và cấu trúc dữ liệu nội bộ | Đã có bản thảo, chưa phải phiên bản gói nội dung phát hành |
| Android debug `0.1.0-sample` | Mốc foundation trước khi tích hợp full corpus | Bản phát triển cũ có 4 chương/113 câu; không đại diện dữ liệu native hiện hành |
| Android debug `0.3.0-full` | Source hiện hành tích hợp toàn bộ nội dung trích xuất | Đã chuẩn bị gói 66 sách/1.189 chương, 31.082 đơn vị text; kết quả build/test đúng phiên bản ở [báo cáo phase](../06-quality/android-foundation.md). Chưa nghiệm thu MVP hoặc nội dung phát hành |
| MVP phần mềm `1.0` | Mục tiêu phiên bản Android đầu tiên | R2 mới có foundation; chưa có release công khai hoặc release tag/REL cụ thể |

Không lấy ngày sửa tài liệu, số lượng frame Figma hoặc báo cáo browser làm ngày phát hành ứng dụng. Debug ID giữ `vn.ngoiloibible.app.sample`, version `0.3.0-full`/code 3 theo [ADR-004](../decisions/ADR-004-full-pdf-content.md); suffix ID giữ tương thích cài đè bản thử, không chỉ phạm vi dữ liệu mẫu. Identity/signing của release và quy ước Git/release còn mở.

## 2. Thay đổi so với khuyến nghị nền tảng trước đây

Tài liệu ngày 24/10/2026 ghi Android là khuyến nghị chờ chốt. Chỉ đạo hiện tại đã chốt Android, vì vậy các mô tả “nền tảng chưa chọn” được giữ ở lịch sử. Foundation hiện dùng Kotlin/Compose, min SDK 26, compile/target SDK 36, Gradle 9.1.0 và AGP 9.0.1 theo ADR-001; test đã chạy trên emulator API 35. Ma trận thiết bị thật, tài khoản và yêu cầu kho tại ngày phát hành vẫn cần xác minh.

[Nghiên cứu nền tảng cũ](../history/pre-baseline-1.0/files/docs/06-nen-tang-va-lo-trinh.md) lưu phí và điều kiện kho đã tham khảo ngày 24/10/2026 cùng URL chính thức. Đợt hợp nhất không tra cứu lại giá/chính sách. Trước khi lên lịch thử nghiệm hoặc nộp kho, người phụ trách phát hành phải kiểm tra lại nguồn chính thức, loại tài khoản/khu vực thực tế, xác minh tổ chức/cá nhân, thử nghiệm bắt buộc và yêu cầu SDK/chính sách dữ liệu tại thời điểm đó. Không dùng con số lịch sử như cam kết chi phí hoặc thời gian duyệt hiện tại.

Trong đợt tài liệu ban đầu chưa cài SDK. Ở phase coding, chủ sản phẩm đã đồng ý điều khoản Android SDK và cho phép cài SDK cục bộ để build; toolchain đã cài và APK debug đã tạo. Chưa mở tài khoản kho, mua dịch vụ, push Git hoặc xuất bản release.

## 3. Mốc lộ trình được giữ nguyên định danh

`R0`–`R4` là mã **mốc lộ trình**, không phải mã risk `R-01` hay release `REL-*`. Giữ các mã cũ để truy vết; trạng thái được cập nhật theo bằng chứng hiện tại.

| Mốc | Phạm vi hiện hành | Điều kiện hoàn thành/chuyển bước | Trạng thái có bằng chứng |
|---|---|---|---|
| R0 — Chuẩn bị nội dung | Trích PDF một lần; bảo toàn nguồn/raw, dựng cấu trúc và dữ liệu phát hành | Ấn bản/quyền/người duyệt được xác nhận; ngoại lệ và chính văn được xử lý; gói có tham chiếu/sơ đồ/checksum và nghiệm thu PDF-AC | Đã trích toàn bộ và đóng gói corpus phát triển 66 sách/1.189 chương, có source map/QA; hiệu đính/giấy phép/gói phát hành còn mở |
| R1 — Prototype đọc | Đọc, chọn đoạn, tìm chữ, dấu trang, hiển thị, Góp ý FR-18 và footer FR-19 trong thiết kế | Nền tảng và MVP đã chốt; luồng được đối chiếu yêu cầu; người dùng mục tiêu thử tác vụ; vấn đề UX có kết quả hoặc quyết định rõ | HTML có các luồng mẫu và báo cáo 25+4 nhóm; chưa có nghiên cứu usability người dùng cuối; Figma chưa đồng bộ |
| R2 — MVP dùng thử | Android đọc offline, tìm chữ, tiếp tục đọc, dấu trang, tùy chỉnh, dữ liệu cá nhân, góp ý và câu footer; không tài khoản | Yêu cầu Must/AC và NFR liên quan đạt trên thiết bị chuẩn; có nội dung được phép dùng với nhóm thử; góp ý có nơi nhận và hỗ trợ; bằng chứng kiểm tra build cụ thể | Foundation source dùng corpus full `0.3.0-full`, 4 nhãn gộp/15 khoảng trống nguồn được bảo toàn; [evidence phase](../06-quality/android-foundation.md) xác định kết quả build/test. Chưa hoàn thành nội dung phát hành, góp ý thật và toàn bộ nghiệm thu |
| R3 — Phát hành công khai | Tài khoản kho, package/signing, metadata/ASO, ảnh thật, chính sách dữ liệu, xét duyệt | Nội dung được duyệt và quyền đủ; kiểm thử release/migration; điều kiện kho hiện hành; release record liên kết build, code/content/schema và bằng chứng | Chưa bắt đầu phát hành; tài khoản/quy trình kho chưa xác minh |
| R4 — Quyết định mở rộng | Phân tích phản hồi dùng thật và chọn nhu cầu tiếp theo | Có bằng chứng nhu cầu, phân tích tác động, quyết định PO và nguồn lực duy trì; cập nhật baseline/change record | Các hướng tương lai được ghi nhận, chưa đưa vào MVP |

R0 và foundation phát triển có thể tiến hành song song với corpus được ghi nhãn chưa duyệt; chỉ đạo dùng dữ liệu đầy đủ không đồng nghĩa đã hiệu đính hoặc có quyền phân phối. Không đổi nhãn bản thảo để vượt điều kiện R0.

## 4. Hiện trạng coding và công việc tiếp theo

Foundation Android và thay corpus mẫu bằng toàn bộ nội dung trích xuất đã được thực hiện trong phạm vi coding được giao. [Báo cáo phase](../06-quality/android-foundation.md) dẫn source, lệnh build, APK/hash và kiểm thử đúng phiên bản. Đây là một phần R2, không phải xác nhận hoàn thành MVP 1.0 hay cho phép phân phối chính văn.

1. Đọc [handover](../00-governance/agent-handover.md), kiểm tra lại repository/branch/trạng thái làm việc và lưu thay đổi người dùng. Workspace audit chưa lộ diện `.git`; không suy đoán có commit làm mốc.
2. Đọc ADR-001 (native stack/OS/build), ADR-002 (AtomicFile/schema 1/no-backup), ADR-003 (ranh giới debug lịch sử) và ADR-004 (corpus full phát triển); không hỏi/chọn lại như chưa tồn tại. Mở ADR mới khi cần thay đổi và ghi ảnh hưởng.
3. Lập slice từ backlog và liên kết yêu cầu, UX, thành phần, test. Giữ ranh giới nội dung và cá nhân, tránh phụ thuộc máy chủ cho đọc offline.
4. Dùng corpus full hiện có để kiểm chứng nhãn gộp/khoảng trống/đọc xuyên sách/tìm kiếm, rồi hoàn thiện nội dung được duyệt và ma trận thiết bị/lifecycle/accessibility. Không xóa heading/chú thích giữa câu bằng phỏng đoán. Dịch vụ góp ý phải chốt nơi nhận/retry/retention trước khi triển khai gửi thật; form native hiện báo chưa cấu hình.
5. Đưa các khoảng trống thẩm định nội dung, thiết bị, privacy/migration và phát hành vào kiểm chứng; không đánh dấu đã giải quyết vì prototype có thông báo minh họa.

Agent mới bắt đầu từ trạng thái đã bàn giao và source hiện có; không dựng lại app từ mockup hoặc lặp bước cài SDK như chưa làm. Những thay đổi nghĩa sản phẩm, quyền nội dung, recipient và phân phối phải có quyết định phù hợp trước phần triển khai phụ thuộc.

## 5. Gate chất lượng và phát hành

| Gate | Bằng chứng phải có | Còn mở hiện tại |
|---|---|---|
| Sẵn sàng foundation | Stack/build/OS đã quyết định; cấu trúc source; lệnh build/test tái lập; corpus phát triển có nhãn | Đã có source, packager full/source map/QA và ADR-001–004; evidence build/test xem báo cáo phase; Git checkout/CI/signing release chưa có |
| Sẵn sàng pilot | Build Android; phạm vi Must/AC đạt, offline được kiểm thử; xử lý lỗi lưu; đọc được trên màn/chữ lớn và trình đọc màn hình; nội dung hợp lệ với nhóm thử | Toàn bộ nghiệm thu native/NFR, thiết bị thật/TalkBack/200% font, nguồn/quyền/duyệt nội dung và góp ý thật còn mở |
| Sẵn sàng gửi góp ý | Nơi nhận, vận chuyển, xác nhận/lỗi/thử lại, email tùy chọn và chính sách dữ liệu; không chặn đọc khi offline | Form native đã có; transport/recipient/retention chưa cấu hình |
| Sẵn sàng public release | Mọi tiêu chí release của baseline đạt; giấy phép; kiểm tra kho mới; ký gói; privacy/backup; nâng cấp và release record | Chưa có gói hoặc bằng chứng tương ứng |

[Kiểm chứng](../06-quality/verification.md) quản lý kết quả và coverage. [Quản lý thay đổi](../00-governance/change-control.md) quản lý tác động và quyết định. Ghi release thật sau khi có build/verification, không tạo release giả để lấp cột traceability.

Chưa cam kết ngày ra mắt, chi phí phát triển hay kích thước đội ngũ. Ước lượng sau khi có quyết định kỹ thuật, nội dung hợp lệ, điều kiện tài khoản và năng lực thực tế; thời gian bắt buộc của kho, nếu áp dụng, không đại diện toàn bộ thời gian dự án.

## 6. Hướng sau MVP

Các nhu cầu đã ghi nhận gồm tìm bằng giọng nói, phát nội dung câu và duy trì thói quen đọc. Ghi chú/tô sáng/xuất nhập/chia sẻ, nếu đang ở nhóm tùy chọn trong backlog, không tự trở thành Must. Theo [nghiên cứu và quyết định](../01-product/research-and-decisions.md) và [phản hồi/thay đổi](../07-feedback/feedback-and-changes.md), mỗi mở rộng cần bằng chứng, phạm vi, quyền dữ liệu/âm thanh/micro khi có và quyết định PO.

iOS được xem lại khi có nhu cầu và nguồn lực; Kotlin/Compose được chọn cho Android foundation, không cam kết tái sử dụng UI sang iOS. Audio/TTS hoặc nhận dạng giọng nói không được đưa vào mô tả kho của MVP trước khi được chọn, xây và kiểm chứng.

## Version trước và sau publish

Theo D-21/CHG-008, [version policy](versioning-policy.md) là nơi duy nhất quy định app version: debug cố định0.1.0-dev; store đầu tiên dự kiến1.0.0/code1 nếu hợp lệ trên Console. Không tăng version theo task. Không coi đây là giấy phép build/upload hoặc gỡ release guard.
