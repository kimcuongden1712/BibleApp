# Chuẩn bị phát hành Google Play 1.0.0

**Hiện hành29/10, docs1.1.12 — tiếp tục D-29/CHG-015:** URL Google Sites do PO cung cấp đã tích hợp vào source; [quan sát trang, kiểm chứng và việc còn mở](privacy-policy-publication.md). Policy công khai còn đoạn draft/retention chưa chốt; source mới chưa có device test hoặc AAB ký.

**Hiện hành D-29 / CHG-015 — 29/10/2026, docs1.1.11:** PO xác nhận đã hoàn tất xác minh tài khoản, listing và App content; tài khoản Personal. Đây là thông tin PO cung cấp, chưa kiểm tra Console. Chuẩn bị ký upload và kiểm build local; chưa upload/publish. Xem [hướng dẫn ký và trạng thái](upload-signing.md). Những trạng thái pending tài khoản bên dưới là lịch sử trước D-29.

Ngày ghi nhận: 29/10/2026 (Asia/Bangkok). **Trạng thái hiện hành D-28: đã build AAB local chưa ký; chưa có AAB ký upload/phê duyệt; chưa upload.** Baseline yêu cầu NL-REQ-1.1; docs1.1.10. D-26/D-27 và CHG-013 là nguồn quyết định mới. Không mặc định hồ sơ public đã được PO duyệt.

## Điểm vào

- [Privacy Policy tiếng Việt — bản nguồn](privacy-policy.vi.md); bản HTML để review/host: [privacy-policy.html](../../../release/privacy-policy.html). HTML được sinh từ Markdown, không sửa riêng.
- [Nội dung listing để copy](store-listing.vi.md); dữ liệu nguồn [store-listing.vi.json](store-listing.vi.json).
- [Data safety và App content dự thảo](data-safety-and-app-content.md).
- [Kế hoạch kỹ thuật và bàn giao release](release-plan.md).
- [Readiness có cấu trúc](readiness.json); [evidence công việc](../../../reports/releases/20261029-preparation/summary.json).
- [Audit trước thay đổi](../../../reports/audits/20261026-google-play-readiness/README.md) giữ nguyên lịch sử; việc bỏ form làm một số phát hiện Data safety/service cần đánh giá lại, không tự sửa audit cũ thành PASS.

## Quyết định đã xác nhận và phần còn mở

| Mục | Giá trị / trạng thái |
|---|---|
| Tên ứng dụng | Ngôi lời: Bible Kinh Thánh — đã chốt |
| Developer display name | Dev7Jobs — PO chốt; chưa xác nhận đây là tên pháp lý |
| Người dùng mục tiêu / thị trường đầu | 18+ / Việt Nam — PO chốt; khác với kết quả IARC và không chứng minh đã có age gate |
| Liên hệ hỗ trợ/privacy | anhtt.coder@gmail.com — PO xác nhận công khai29/10 |
| Tài khoản Console | PO báo đã thanh toán, gửi danh tính và đang chờ Google; phone verification chưa hoàn tất; chưa độc lập xem Console; account type chưa biết |
| Chính văn | Giữ PDF hiện tại; quyền/ấn bản/người duyệt chưa xác minh, không gắn nhãn VIE1934/Public Domain cho bản này |
| Góp ý | D-27: chỉ hiển thị đúng copy PO, không form/email input/payload/send/auto mở mail app |
| Email hỗ trợ ngoài app | Người dùng tự dùng ứng dụng email; chính sách retention mailbox còn cần chốt trước public policy; xác minh danh tính Console là việc riêng |
| Package production | vn.ngoiloibible.app — cấu hình hiện có, cần xác nhận Console trước upload |
| Giá / category | Đề xuất miễn phí / Sách và tài liệu tham khảo; chưa ghi là PO đã chọn trong Console |
| Version | Store dự kiến1.0.0 và mã chưa dùng; debug0.1.0-dev/code5 giữ nguyên |

## Việc có thể thực hiện ngay

Review copy và policy, chuẩn bị hosting tĩnh và URL (chưa publish), kiểm debug contact-only, kiểm quyền/APK, hoàn thiện kế hoạch signing/content release. Nguồn dữ liệu/quyền là phụ thuộc riêng với account verification: không cần chờ Google để chuẩn bị các phần độc lập.

## Việc chưa hoàn tất

AAB/signer/Play App Signing, content review/license, public policy URL và liên kết trong app, test release/16KB/API26/36/realdevice, Console declarations/closed test/production access. Không gọi APK debug là bản release. Không tạo release tag/commit giả; Git metadata chưa có.

## Assets cửa hàng dự thảo

[Icon512PNG](../../../release/store-assets/icon-512.png) và [featuregraphic1024×500](../../../release/store-assets/feature-graphic.png), [nguồnSVG](../../../release/store-assets/feature-graphic.svg). Tạo từ vector icon hiện có và artwork gốc không dùng chính vănPDF; chưa phải PO duyệt thiết kế cuối. Screenshot bảnrelease thật còn chờAAB/contentrights.

## Cập nhật D-28 — release assets

[JSON/loader và build release local](../../06-quality/release-content-packaging.md) thay trạng thái debug-only của phần chuẩn bị ban đầu. Publication/signing status không được tự đổi; xem report đúngrun.
