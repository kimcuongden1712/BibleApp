# Hồ sơ rà soát tài liệu — Ngôi lời: Bible Kinh Thánh

> **Hồ sơ lịch sử.** Sau audit, chủ dự án xác nhận yêu cầu final và chỉ đạo hợp nhất toàn bộ tài liệu. Cổng chờ hợp nhất trong hồ sơ cũ không còn áp dụng. Đọc [SSOT hiện hành](../../README.md), [baseline NL-REQ-1.0](../../00-governance/baseline.md) và [handover](../../00-governance/agent-handover.md). Các line references/kiểm tra bảo toàn cũ phản ánh trạng thái trước biên tập; bản gốc nằm trong [history](../../history/pre-baseline-1.0/README.md). Không chạy validator audit cũ để kết luận tài liệu current phải còn giống trước hợp nhất.

Ngày rà soát: **25/10/2026**. Trạng thái: **Draft — chờ chủ dự án xem xét**.

Đây là kết quả **Stage 1: kiểm kê** và **Stage 2: báo cáo, đề xuất cấu trúc**. Chưa hợp nhất, di chuyển, thay thế tài liệu gốc; chưa thiết lập SSOT chính thức hoặc đóng băng baseline. Hồ sơ này không phải giấy phép bắt đầu lập trình tính năng.

## Thứ tự đọc

1. [Báo cáo rà soát](audit-report.md): hiện trạng có bằng chứng, mâu thuẫn, khoảng trống và các quyết định cần chủ dự án xác nhận.
2. [Đề xuất cấu trúc và quản trị SSOT](proposed-structure-and-governance.md): mỗi chủ đề có một nơi có thẩm quyền; cách giữ lịch sử, quản lý thay đổi và phiên bản.
3. [Kiểm kê từng artifact](artifact-inventory.csv): tài liệu, mã prototype, script, dữ liệu, báo cáo, ảnh và nguồn bên ngoài.
4. [Ma trận khoảng trống truy vết](traceability-gaps.csv): FR/NFR hiện có và hai thay đổi chưa được cấp ID yêu cầu; đây là ánh xạ phục vụ audit, chưa phải ma trận được phê duyệt.
5. [Bàn giao tạm cho agent tiếp theo](handover-draft.md): trạng thái thực tế và giới hạn công việc được phép trước cổng duyệt.
6. [Quan sát máy đọc được](observations.json), [kết quả kiểm tra hồ sơ](validation.json).

## Tái kiểm tra

Chạy bằng Python 3 với thư viện chuẩn, tại thư mục dự án:

```text
python docs/audits/2026-10-25/validate_audit.py
```

Script chỉ đọc tài liệu/metadata và ghi `validation.json` trong hồ sơ audit. Không chạy kiểm thử ứng dụng, dựng lại prototype hoặc đổi dữ liệu người dùng.

`capture_audit.py` ghi nhận lại một snapshot tại thời điểm chạy. Không chạy đè `observations.json` để chứng minh các file chưa thay đổi so với snapshot cũ; hãy dùng `validate_audit.py`. Khi cần một audit mới, giữ nguyên hồ sơ này và tạo hồ sơ mới theo quy trình đã được duyệt.

## Cổng duyệt hiện tại

Chủ dự án cần xem báo cáo và đề xuất trước khi cho phép hợp nhất tài liệu. Việc duyệt phương án tổ chức **khác** với duyệt từng yêu cầu sản phẩm và **khác** với phê duyệt baseline cuối cùng. Những quyết định chưa có câu trả lời được giữ là `Unknown` hoặc `Proposed`; không tự chuyển thành `Approved`.
