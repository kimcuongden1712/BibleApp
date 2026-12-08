# Tài nguyên thiết kế — Ngôi lời: Bible Kinh Thánh

Đây là asset guide của **NL-REQ-1.0**. Hành vi sản phẩm, screens/flows và UX findings được định nghĩa duy nhất tại **[UX specification](../docs/03-ux-ui/ux-specification.md)**; không coi README này là bộ yêu cầu thứ hai.

## Mở và đọc thiết kế

- [Prototype HTML 0.3.0](prototype.html): review tương tác đọc/tìm/lưu/hiển thị/Cài đặt/Góp ý trên 4 chương và 113 câu mẫu chưa hiệu đính.
- [Overview tám màn chính](mockup-overview.png); [form Góp ý](screens/09-feedback.png), [xem trước góp ý](screens/10-feedback-preview.png), [footer có địa chỉ](screens/11-settings-footer-live.png).
- [Tokens hiện hành](tokens.json): nguồn giá trị định lượng; không tự lấy token v0.1 nhúng trong generated Figma script ghi đè.
- [File Figma gốc](https://www.figma.com/design/HEP1h675BGTd6rVhVtn4H4), [handoff ledger](figma-handoff.json), [lần thử sync đã ghi](figma-revision-attempt.json). Figma có lịch sử 22 frame/477 reactions nhưng còn lỗi ô số và chưa sync v0.2/v0.3; không suy QA hoàn tất từ số lượng.

UX spec và thay đổi PO mới nhất quy định hành vi hiện hành. HTML là ví dụ tương tác; Figma là artifact editable được giữ nguyên. Không replay các script tạo Figma/pending cũ như yêu cầu hiện tại hoặc dựng lại file để che khác revision.

## Source và derived files

`prototype-fragment.html` chứa markup/CSS; `prototype-app.js` chứa behavior; `prototype-data.json/.js` là fixture; `prototype-shell.html` là wrapper. `scripts/build_prototype.py` tạo `prototype.html` và bản inline ngoài workspace. Không sửa riêng generated HTML hoặc duy trì một fixture khác mà không cập nhật nguồn/quy trình.

Standalone dùng dữ liệu/icon cục bộ và không có feedback endpoint. Bản inline có adapter host tùy chọn lưu trạng thái book/chapter/verse vào widget state; không mô tả mọi surface là không có tích hợp host. Không có native analytics/sync/feedback service đã được triển khai. Góp ý trong prototype chỉ xem trước, chưa gửi thật.

## Kiểm chứng và tái lập

[Verification](../docs/06-quality/verification.md) và [TEST registry](../docs/06-quality/test-registry.json) dẫn đúng case/evidence. Reports hiện có: [25 nhóm chính](prototype-qa.json) và [4 nhóm lỗi lưu](prototype-failure-qa.json), gắn HTML hash. Snapshot bất biến cùng source/script nằm tại [history](../docs/history/pre-baseline-1.0/README.md). Không rerun application tests trong đợt docs.

Build/test/export hiện phụ thuộc các absolute runtime/browser/font paths của máy; [technical spec](../docs/04-architecture/technical-specification.md) ghi prerequisites/lệnh và giới hạn portability. Verifier hiện xuất mười trạng thái, exporter gallery riêng xuất tám màn. Chưa có build Android hoặc bằng chứng TalkBack/font hệ thống 200%/offline native.

[SSOT index](../docs/README.md) và [handover](../docs/00-governance/agent-handover.md) là điểm bắt đầu cho agent tiếp theo. Không sửa asset trong snapshot lịch sử.

## Icon Android hiện tại

[Icon Bible outline](app-icon/icon.svg), [preview](app-icon/preview.png); sinh bằng scripts/android/generate_app_icon.ps1. D-20: icon mới chờ build/launcher QA; HTML/Figma gốc giữ nguyên.
