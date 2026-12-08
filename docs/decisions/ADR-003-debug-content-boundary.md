# ADR-003 — Ranh giới nội dung debug và phát hành

Ghi nhận: 26/10/2026. Trạng thái: **Accepted**. Liên quan FR-02/04/16/17 và điều kiện nội dung của NL-REQ-1.0.

**Cập nhật cùng ngày:** giới hạn fixture bốn chương bên dưới là quyết định của bước foundation ban đầu, đã được thay bằng [ADR-004](ADR-004-full-pdf-content.md) theo yêu cầu dùng toàn bộ dữ liệu PDF. Ranh giới debug/phát hành và yêu cầu duyệt nội dung vẫn có hiệu lực. Giữ nội dung quyết định trước để truy vết.

## Quyết định

Chỉ chép fixture hiện có 66 sách metadata, 4 chương, 113 câu vào `app/src/debug/assets/`. Script Python chuẩn bị fixture kiểm tra schema/provenance/định danh và giữ nguyên byte của nguồn. Manifest debug ghi `release_ready:false` và checksum; loader xác minh checksum và trạng thái chưa duyệt, không chuẩn hóa hoặc viết lại chính văn.

Source headings/sections được giữ trong model và reader; không nhập chúng vào chính văn tìm kiếm. Edition phát triển dựa trên hash nguồn và có prefix sample, không gán tên ấn bản chính thức.

Không có asset corpus trong `src/main` hoặc `src/release`. `preReleaseBuild` bị chặn cho tới khi có quy trình tích hợp gói được duyệt; không có công tắc đổi nhãn fixture thành release-ready. Debug application ID/label phân biệt bản thử. Thông tin giới hạn nội dung nằm ở Về Ngôi lời; hộp câu giữ nguyên thiết kế không có dòng trạng thái thẩm định.

## Phần chưa có

Chưa có gói release được hiệu đính, giấy phép, reviewer, manager cập nhật/rollback hoặc schema nội dung phát hành. 40 chương draft cần rà soát vẫn là công việc nội dung riêng. Build debug thành công không vượt release gates và không cho phép xuất bản corpus.

Fixture tests, native loader/screen tests và build evidence được ghi trong [báo cáo phase](../06-quality/android-foundation.md). HTML/Figma gốc và snapshot lịch sử không được thay đổi để tạo bằng chứng native.
