# D-25 — palette sáng theo prototype

Ngày26/10/2026, CHG-012. **Source đã sửa, chưa build APK/Android, chưa có ảnh thiết bị mới.** Cộng dồn D-23/D-24; APK0.1.0-dev đã giao chưa chứa delta mới. Đây là thay đổi light UI theo PO, không đổi app version hoặc dependencies.

Đã đọc CSS của ngoi-loi-prototype.html hiện có và Theme.kt. Nền/chữ/xanh cơ bản vốn trùng; các role phụ/default Material3 và ánh xạ component cần được chỉ định rõ. [Report](../../reports/ux/20261026-light-palette/summary.json) ghi24role comparisons với CSS và source/prototype hashes, cùng mapping cho fields/list/nav/chip/sheet/hint/picker. DarkColorScheme được so với snapshot trước và giữ nguyên.

| Vai trò | Màu |
|---|---|
| Nền giấy | #F7F4ED |
| Nền ô/card/thanh tab | #FFFEF9 |
| Chữ chính/phụ | #233A32 / #5C6B62 |
| Nút/điểm nhấn xanh | #1F4B3E |
| Chữ trên nút xanh | #FFFEF9 |
| Vùng chọn/helper | #E2EBDF |
| Đường viền | #DCDDD3 |
| Lỗi | #9E342B |
| Overlay sheet | #09201670 |

Theme source gán light surface container/tertiary/inverse roles theo palette này để tránh fallback khác. SurfaceTint cùng màu surface; Navigation light elevation0, màu selected/muted rõ. Ô nhập light nền surface/viềnline/focusgreen; sách/ambiguous list nền giấy; chip history surface/green; hintsoft; inactive picker circle paper/line. Helpers dark giữ default trước và không sửa NightColors. Giao diện theo hệ thống dùng cùng light branch khi OS sáng.

Ngoại lệ được giữ có nguồn: highlight kết quả tìm kiếm vẫn **vàng và đậm theo FR-08**, dù CSS prototype cũ dùng softgreen. D-25 được áp dụng cho general light UI; không tự đổi quyết định semantic đã chốt về đánh dấu từ. Viền component #DCDDD3 lấy từ CSS hiện tại, có khác controlBorder#77877B trong token lịch sử. UX D-25 ghi override rõ, original design/tokens.json/HTML/Figma không bị sửa.

Static audit không thay compile/lint hoặc screenshot/pixel comparison/accessibility. Khi PO cho phép build phải kiểm trên native cả Đọc/search/picker/Aa/settings/Góp ý/dialog, trạng thái focus/error/disabled/selected và dark regression. Chưa chạy các kiểm tra đó, không phát hành hoặc tuyên bố giao diện thiết bị đã đạt.

## Cập nhật sau PO yêu cầu build

Các mục chưa build/Android NOT_RUN ở trên mô tả trạng thái trước run mới. [Latest APK](latest-apk.md) nay có build/lint/native evidence cho D-23–D-25 cùng source hashes, ảnh và giới hạn; không ghi ngược các kết quả cũ. Email POST/Inbox và các gate rộng khác vẫn chưa nghiệm thu.
