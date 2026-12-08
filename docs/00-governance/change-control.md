# Quản trị tài liệu và thay đổi

Phiên bản 1.0 — áp dụng cho [baseline NL-REQ-1.1](baseline.md).

## Một nguồn định nghĩa

Theo [index](../README.md), yêu cầu FR/NFR/BR chỉ định nghĩa tại product specification, US/AC chỉ định nghĩa tại backlog, hành vi màn hình tại UX specification và giá trị thị giác tại `design/tokens.json`. Ma trận giữ quan hệ giữa chúng, không tạo một chuẩn yêu cầu thứ hai. Handover tóm tắt trạng thái và liên kết; không ghi đè đặc tả.

Hồ sơ lịch sử là evidence, không phải đặc tả hiện hành. Nếu code, HTML, Figma và tài liệu khác nhau, ghi mismatch với ID và phạm vi; không âm thầm chọn theo ngày sửa file. Với phạm vi sản phẩm đã chốt, coding agent phải theo baseline hoặc xin quyết định cho thay đổi có ý nghĩa sản phẩm.

## Trạng thái

| Status | Nghĩa |
|---|---|
| Approved / Final | Có xác nhận chủ dự án cho nội dung/phạm vi/revision được nêu; không đồng nghĩa implemented |
| Proposed | Một lựa chọn/khuyến nghị chưa được quyết định |
| Draft | Nội dung đang hoàn thiện hoặc review |
| Superseded | Được thay thế bằng revision/decision mới, có link và ngày hiệu lực |
| Historical | Bằng chứng cho thời điểm trước; không dùng làm yêu cầu hiện hành |
| Unknown | Không có bằng chứng đủ để xác định |

Mỗi item còn có implementation status riêng: `not-started`, `prototype-only`, `implemented`, `verified`, `released`, `blocked`, `deferred`. Phải ghi surface: HTML, Figma hoặc Android. Một test browser đã đạt không biến một story Android thành verified.

Metadata tối thiểu: stable ID, mô tả, nguồn/rationale, phạm vi và priority, approval status, implementation status, owner theo vai trò, dependency, target release/milestone, evidence hoặc open decision. Không ghi ngày phê duyệt từ ngày sửa file; nếu chỉ có ngày nguồn được ghi nhận, nói rõ điều đó.

## ID và lịch sử

Giữ ID cũ, kể cả zero-padding: FR-01 không đổi thành FR-001. D-01 là quyết định sản phẩm; ADR dành cho quyết định kiến trúc khi được chọn. UX-01–12 là findings lịch sử, F-01–09 là screen, UF-01–07 là flow; không tái sử dụng chúng cho nghĩa khác.

Một ID có đúng một định nghĩa canonical và có thể có nhiều tham chiếu. Item bị bỏ hoặc thay thế giữ ID, lý do và link thay thế; không cấp lại ID đó. Namespace mới được ghi trong index/registry trước khi cấp. TEST-P/F được đăng ký cho case browser đã có; TEST-A là kế hoạch nghiệm thu đầy đủ chưa chạy. TEST-JVM, TEST-FIXTURE và TEST-ANDROID là các case thành phần có tên/evidence thực; giữ ID bằng catalogue khi thêm/sửa case, không đánh lại số khi thứ tự thay đổi. Không gán kết quả bằng suy luận.

## Quy trình thay đổi

**Nguồn → impact analysis → quyết định PO → cập nhật baseline/docs → implementation → verification → release record.**

Một change có thể là một hàng trong [change register](../07-feedback/feedback-and-changes.md), nhưng phải có:

1. Nguồn thật: phản hồi chủ dự án/người dùng, defect, constraint hoặc quyết định kỹ thuật; lý do cần thay đổi.
2. IDs bị ảnh hưởng: goal, FR/NFR/BR, US/AC, UX/screen, component/ADR, TEST và release; trường thiếu ghi rõ.
3. Hành vi trước/sau, ảnh hưởng dữ liệu/offline/privacy/licensing/compatibility; phương án và phần chưa biết.
4. Kết quả quyết định, người/role, ngày và revision. Deferred/rejected không được hiểu thành approved.
5. File và implementation thay đổi; case/result/evidence; known limitation và release nhận thay đổi.

Sửa typo/link không đổi nghĩa có thể ghi chung trong changelog. Không cần ADR cho sửa chính tả. Thay đổi scope, cách lưu/gửi dữ liệu cá nhân, quy tắc nội dung hoặc trải nghiệm đã chốt phải có decision/approval phù hợp trước khi thực hiện. Lựa chọn implementation bên trong phạm vi được giao cần ADR và kiểm chứng, không tự ghi thành quyết định sản phẩm của PO.

## Version 2/3 và release

- Giữ một bộ đặc tả hiện hành. Mỗi revision baseline có manifest và delta so với revision trước.
- Gắn commit thật khi có Git; trước đó không tự tạo commit hash/tag giả. Không push hoặc xuất bản chỉ vì đã hoàn thành tài liệu.
- Record release chỉ được tạo với trạng thái planned khi có kế hoạch rõ, hoặc released khi có build/evidence thực. “MVP 1.0” hiện là target; prototype 0.3.0 không phải app release.
- Release record cần baseline, CHG/FR IDs, build/checksum, environment, tests/UAT, known issues, nội dung/quyền và migration/compatibility nếu áp dụng.
- Chỉ mở rộng voice/audio/habits/notes/sync khi change tương ứng được chọn. Không suy version 2 là đã cam kết tất cả backlog deferred.

## Evidence và kiểm tra trước bàn giao

Lưu evidence theo revision/run, gồm source/build hash, test case và script, runtime/device/data, thời gian, result và limitations. Không ghi đè report đã dùng để nghiệm thu. Tách `planned`, `not-run`, `recorded-pass` và `independently-rerun-pass`.

Trước bàn giao: kiểm tra IDs/links; mọi Must có AC quan sát được; mọi requirement có source/status; mọi implemented claim có code/build; mọi verified claim có report phù hợp; UX findings có disposition theo surface; open decisions và release gates được giữ rõ. Dùng `python scripts/docs/validate_baseline.py` để kiểm tra tính toàn vẹn tài liệu; công cụ này không nghiệm thu ứng dụng.

Namespace TEST-MAIL được thêm trong docs1.1.1 cho backend Google-services mock. Giữ case IDs/names/sourcehash và scope mock; không dùng để đóng nghiệm thu live-email AC-12.4.
