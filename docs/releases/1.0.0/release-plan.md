# Bàn giao chuẩn bị bản release

Ngày29/10/2026. Công việc hiện tại: chuẩn bị policy/listing và release; PO bổ sung bỏ form góp ý. Không có ủy quyền upload, publish, mua hosting hoặc gửi mail ngoài. Không đổi PDF thành VIE1934 bằng cách sửa nhãn manifest.

## Đã chuẩn bị

- Bộ policy/listing/App content và readiness đi kèm; [summary và kiểm chứng](../../../reports/releases/20261029-preparation/summary.json).
- Android contact-only: copy chính xác, không input/send; pipeline gửi và endpoint config đã bỏ, INTERNET đã bỏ. Transport cũ chuyển sang androidTest chỉ để giữ các kiểm tra mock lịch sử; backend cũ và core model cũ được giữ, không nối với main app.
- Version local0.1.0-dev/code5; public candidate dự kiến1.0.0/codechưa dùng theo [version policy](../../05-delivery/versioning-policy.md). Chính văn/checksum/edition không đổi.
- Snapshot256file docs1.1.8 trước sửa tại [manifest](../../history/NL-REQ-1.1-docs-1.1.8/manifest.json). Evidence cũ không bị viết lại thành pass cho code mới.

## Đường tạo AAB sau khi đủ đầu vào

1. Chốt quyền/edition/chính văn/checksum và gói release. Loader hiện yêu cầu unreviewed, assets chỉ debug, guard cố ý chặnrelease; cần thay đúng hợp đồng khi có gói được duyệt. Chưa thực hiện việc này vì chưa có bằng chứng quyền/duyệt.
2. Xác nhận package `vn.ngoiloibible.app` trên Console trước upload; khác `.sample`, không tự chuyển dữ liệu giữa hai app.
3. Chủ tài khoản tạo/giữ upload keystore ngoài repo, backup an toàn và chọn Play App Signing. Chưa tạo key hoặc secret. Có thể cấu hình signing qua biến môi trường local; không truyền mật khẩu bằng CLI/log hoặc lưu docs.
4. Tạo bảnAAB được ký upload, name1.0.0/code1 chỉ khi Console xác nhận chưa dùng. Command mục tiêu (hiện bị chặn đúng thiết kế): `./gradlew :app:bundleRelease -PappVersionName=1.0.0 -PappVersionCode=1`. Đây chưa là lệnh tạo được release hiện tại và không được tự dùng debugkey thay signer.
5. Kiểm R8, release dependencies/SBOM/licenses, manifest khôngdebuggable/khôngINTERNET/khôngPreviewActivity, corpus đúng, AABsigner và APKs sinh từbundle. Chạy16KB/API26/35/36/realdevice, offline/lifecycle/font200%/TalkBack/performance theo NFR hiện hành.
6. Host policy bản đã duyệt (không có draft/banner/placeholder), thêm linktrongapp, kiểm URL khônglogin/geoblock, review Data safety/listing theo artifact thực.
7. Hoàn tất Console declarations/testing; PO duyệt candidate rồi mới thao tác upload/Sendforreview khi được giao.

Nguồn: [AAB và ký](https://developer.android.com/studio/publish/app-signing), [Target API](https://support.google.com/googleplay/android-developer/answer/11926878). Source target36 hiện phù hợp; không cần đổi SDK trong nhiệm vụ này.

## Việc chủ tài khoản cần làm bên ngoài

- Xác nhận loại tài khoản Cá nhân/Tổ chức; hoàn tất identity/contact/device theo Console.
- Chỉ khi muốn ngừng endpoint cũ: tự đặt Script property FEEDBACK_ENABLED=false trong đúng Apps Script project. Không xóa thư hoặc receipts; code APK cũ vẫn có thể gọi dịch vụ nếu endpoint còn bật. Agent chưa thay deployment/properties.
- Quyết định retention thư ngoàiapp/các thư cũ; email liên hệ công khai đã chốt.

## Checklist nghiệm thu trước submission

- [ ] Quyền nội dung, người duyệt, content package và source/edition xác minh.
- [ ] Policy nhận diện app/Dev7Jobs, retention/date/publicURL và in-app link hoàn tất; Data safety khớpAAB.
- [ ] Upload signing/Console package/code và AAB/APKs kiểm chứng.
- [ ] Release tests/device/accessibility/16KB/performance có kết quả đúngartifact.
- [ ] IARC,18+target,Vietnam,Ads/Appaccess và các declarationđúng.
- [ ] Storeicon/featuregraphic/screenshotrelease đã duyệt, đủ quyền dùng; không dùng mockup làm ảnh appthật.
- [ ] Account/testing/productionaccess đủ, PO cho phép submit; có releasenotes/monitoring và phương án update.

Kết quả readiness là danh sách bằng chứng còn thiếu, không phải giấy chứng nhận tuân thủ. Không chạy script sample, không điền câu nguồn vắng hoặc xóa dữ liệu người dùng để làm test đạt.

## D-28 — cập nhật sau chuẩn bị

Bước tích hợp JSON/loader release đã triển khai theo [ADR-010](../../decisions/ADR-010-release-content-packaging.md), [build/evidence](../../06-quality/release-content-packaging.md). Không còn cần gỡ lỗi chặn vô điều kiện như trạng thái lịch sử ở trên; verifyReleaseContent giữ kiểm integrity. AAB tạo cục bộ nếu build thành công vẫn unsigned, khôngupload. Quyền nội dung/duyệt và uploadsigning/Console còn riêng.
