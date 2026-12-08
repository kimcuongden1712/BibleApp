# Kích hoạt gửi Góp ý tới Gmail

**Lịch sử — D-27 ngày29/10/2026:** bản Android mới không gọi dịch vụ này; chỉ hiển thị email liên hệ. Chủ sản phẩm trước đó đã xác nhận nhận được thư. Các bước và chẩn đoán dưới là lịch sử/vận hành APK cũ; agent chưa tắt endpoint, chưa thayScriptproperties hoặc xóa dữ liệuGoogle. Nếu chủ tài khoản muốn ngừng kênh cũ, tự đặt FEEDBACK_ENABLED=false.

Người nhận cố định: **anhtt.coder@gmail.com**, do PO cung cấp26/10/2026. Theo D-24, email người góp ý **bắt buộc** và dùng làm Reply-To, không thay người nhận. App gửi trực tiếp tới web app Google Apps Script; người đọc không phải mở Gmail hoặc đăng nhập. Script chạy bằng quyền của tài khoản Google vận hành, dùng MailApp gửi thư. Không có mật khẩu hoặc khóa gửi mail trong APK.

**Hiện trạng26/10:** URL /exec do PO cung cấp đã ở app/feedback.properties. GET mới nhất trả HTTP200 nhưng HTML báo thiếu doGet, không phải JSON health; [report](../../reports/feedback/20261026-required-email/endpoint-health-network.json). Source Code.gs đã có doGet/doPost và required-email validation, chưa được agent triển khai vào tài khoản Google; OAuth/deployment thực tế chưa xác minh và chưa gửi thư thử. Sửa code trong repo không tự cập nhật bản /exec.

## Khắc phục endpoint hiện tại — cần chủ tài khoản thực hiện

1. Mở **đúng project** Google Apps Script đang sở hữu URL /exec trong app/feedback.properties; chép toàn bộ [Code.gs hiện tại](Code.gs), Save. Phải có cả doGet và doPost ở cấp cao nhất, không bọc chúng trong hàm khác. Giữ [manifest](appsscript.json) và người nhận cố định.
2. Run authorizeMailService và cấp quyền gửi mail nếu Google yêu cầu; hàm chỉ kiểm quota, không gửi thư. Kiểm Script properties có FEEDBACK_ENABLED=true.
3. **Deploy → Manage deployments → chọn đúng web app → Edit (bút chì) → Version: New version → Deploy**. Kiểm Execute as Me/Anyone cho app không đăng nhập. Cập nhật deployment đang dùng để giữ URL; chỉ Save chưa đổi version của /exec. Nếu tạo deployment khác làm đổi URL, cần cập nhật cấu hình app ở bước build được PO cho phép.
4. Mở lại /exec. Health đúng trả JSON có service=ngoi-loi-feedback, enabled=true; không phải trang lỗi/đăng nhập. GET không gửi thư và chưa chứng minh POST/MailApp/Inbox thành công. Sau đó chủ app thử góp ý với email hợp lệ và đối chiếu receipt/mailbox, hoặc ủy quyền riêng việc thử thư.

Google mô tả việc cập nhật code bằng version mới tại [Deployments](https://developers.google.com/apps-script/concepts/deployments) và phân biệt GET/doGet với POST/doPost tại [Web apps](https://developers.google.com/apps-script/guides/web). Các bước này chưa được agent thực hiện trên tài khoản ngoài. Không đưa password/token/OAuth vào APK hoặc gửi cho agent.

## Anh cần thực hiện một lần

1. Mở [Google Apps Script](https://script.google.com/), đăng nhập tài khoản Google dùng để vận hành và tạo **New project**. Đặt tên `Ngôi lời Feedback`.
2. Chép toàn bộ [Code.gs](Code.gs) vào file Code.gs trong trình soạn thảo. Trong Project Settings bật hiển thị manifest `appsscript.json`, rồi chép [manifest](appsscript.json). Script chỉ yêu cầu scope gửi mail; không đọc hộp thư hoặc truy cập Drive.
3. Chọn hàm **authorizeMailService**, bấm Run và xem/cấp quyền Google cho code vừa chép. Hàm này kiểm tra quota, không gửi thư thử. Không cung cấp mật khẩu, token hoặc mã xác minh cho coding agent.
4. Trong Project Settings → Script properties, thêm `FEEDBACK_ENABLED` = `true` sau khi đã xem code/địa chỉ nhận. Có thể đặt lại `false` để dừng nhận bất cứ lúc nào.
5. Chọn **Deploy → New deployment → Web app**. Chọn Execute as **Me**, quyền truy cập **Anyone** để app không cần tài khoản. Nếu tài khoản/chính sách Google không cho tùy chọn này, chưa thể dùng endpoint cho người đọc vô danh; cần xử lý quyền tài khoản trước, không nhúng thông tin đăng nhập vào APK.
6. Copy **Web app URL** kết thúc bằng `/exec`, ví dụ `https://script.google.com/macros/s/<deployment-id>/exec`. Mở URL trên trình duyệt để kiểm tra JSON có `service: ngoi-loi-feedback`, `enabled: true`. GET không gửi mail.
7. Gửi **URL /exec** cho coding agent để cấu hình và build APK. Không gửi mật khẩu/tokens. URL này là địa chỉ API công khai, không phải khóa bí mật.

Khi đổi code ở Apps Script, tạo phiên bản deployment mới; chỉ Save không đảm bảo `/exec` chạy code mới. Xem [hướng dẫn web apps](https://developers.google.com/apps-script/guides/web).

## Build sau khi có URL thật

Tại root dự án, dùng toolchain đã nêu trong [hướng dẫn Android](../../docs/06-quality/android-foundation.md). Thêm Gradle property công khai:

```powershell
.\gradlew.bat :app:assembleDebug -PfeedbackEndpoint=https://script.google.com/macros/s/DEPLOYMENT_ID/exec
```

Cũng có thể cấu hình `feedbackEndpoint` trong Gradle user properties của máy build. Không dùng URL ví dụ như endpoint thật. App chỉ chấp nhận HTTPS/host Google đúng dạng `/macros/s/.../exec`, kiểm tra receipt khớp mã yêu cầu. Google ContentService chuyển hướng kết quả sang `script.googleusercontent.com`; transport chỉ theo chuyển hướng kết quả tới host đó. [Content Service](https://developers.google.com/apps-script/guides/content).

## Thử nhận thư thật sau khi kích hoạt

Trên bản APK đã cấu hình, tự nhập một góp ý thử và bấm Gửi. Đối chiếu mã `NL-...` trong app với email tại anhtt.coder@gmail.com, xem cả Spam nếu cần. Sau đó thử mất mạng/thử lại, kiểm tra không trùng thư. Việc thử này gửi email thật, do chủ ứng dụng thực hiện hoặc ủy quyền riêng; các test cục bộ không gửi thư.

UI chỉ xác nhận dịch vụ email đã tiếp nhận, không đảm bảo thư đã xuất hiện trong Inbox hay đã được đọc. Từ code/backend mock hoặc HTTP200 riêng lẻ không được đánh dấu nghiệm thu gửi mail thật.

## Quota, dữ liệu và vận hành

- Mặc định tối đa20yêu cầu gửi mới/ngàyUTC, còn kiểm tra MailApp quota trước gửi. Đây là giới hạn bảo vệ hộp thư, không phải xác thực người dùng/chống spam hoàn chỉnh. API công khai có thể bị lạm dụng làm cạn quota; chỉ gửi được tới địa chỉ cố định, không cho client chọn người nhận. Tăng quy mô cần cơ chế xác thực/chống abuse khác.
- Google có [quota theo loại tài khoản](https://developers.google.com/apps-script/guides/services/quotas), có thể thay đổi. Không đảm bảo miễn phí/vận hành vô hạn. Không cần thuê hosting hoặc tên miền riêng cho phương án này.
- Thư gồm loại, nội dung và email người dùng tự nhập; email đó chỉ dùng Reply-To. Không đính kèm câu đang đọc, lịch sử tìm kiếm, dấu trang hoặc dữ liệu thiết bị.
- Script properties chỉ giữ hash payload/mã/trạng thái gửi trong24giờ để chống trùng; không giữ bản góp ý/email trong properties hoặc log. Cleanup chạy khi có yêu cầu; bản mail nằm trong hộp thư theo chính sách do người vận hành chọn, cần công bố trước release.
- Nếu sendMail/tiến trình dừng ở trạng thái không chắc, trả `UNCERTAIN`; cùng mã không tự gửi lại trong24giờ để tránh nhân đôi sau timeout. Chủ vận hành cần đối chiếu mã trong mailbox trước xử lý thủ công. Sau cửa sổ24giờ không đảm bảo chống trùng. Đây không phải hàng đợi nền hoặc cam kết exactly-once.
- Chỉ tài khoản triển khai cần quyền Google gửi mail. Không truyền OAuth/password cho người đọc, không bật Gmail read scope.

## Kiểm thử không gửi email

```powershell
node backend/feedback-apps-script/test.cjs --output reports/feedback/<run-moi>/backend-tests.json
```

Test dùng Google services giả lập: recipient cố định, email bắt buộc/Reply-To, validation, receipt/retry, quota/lock, failure, không lưu nội dung cá nhân. Chọn report path mới; script từ chối ghi đè evidence cũ. Run D-24 tại reports/feedback/20261026-required-email/backend-tests.json; không chứng minh Google deployment hoặc delivery thật.
