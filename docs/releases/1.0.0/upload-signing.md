# Gói upload — công việc hiện tại và bàn giao

D-29/CHG-015, 29/10/2026, baseline NL-REQ-1.1, docs1.1.11. [Evidence](../../../reports/releases/20261029-upload-preparation/summary.json). Không upload hoặc publish trong task này.

## Trạng thái đã xác nhận

Chủ dự án báo hoàn tất xác minh tài khoản, listing và App content; tài khoản Personal. Chưa trực tiếp xem Console hoặc câu trả lời đã khai báo. Không tự chuyển rights/content-review/URL/signing/test thành approved từ thông tin này.

Gói runtime đầy đủ đã stage theo ADR-010. ADR-011 bổ sung ký upload cục bộ; giữ debug version/key và PDF/JSON nguyên byte. Build mặc định không có biến ký vẫn unsigned. Không dùng AAB unsigned hoặc APK smoke ký debug để upload.

## Đầu vào còn thiếu

1. URL Privacy Policy thực tế đã khai báo: kiểm truy cập công khai, nội dung chính sách và thêm liên kết trong app. Không bịa URL hoặc tự host/publish. Hoàn tất App content trên Console không chứng minh có link trong APK.
2. Upload keystore có sẵn, alias và certificate fingerprint. Chỉ gửi đường dẫn/alias; mật khẩu nhập trên máy ở prompt local, không gửi chat. Nếu chưa có, tạo bằng Android Studio theo mục sau. Không tạo khóa mới nếu khóa đã đăng ký mà chưa kiểm tra.
3. PO xác nhận chưa upload APK/AAB vào ứng dụng này: chuẩn bị 1.0.0/code1; vẫn phải kiểm Console trước khi upload nếu xuất hiện bản khác sau thời điểm xác nhận.
4. Quyền/duyệt corpus và nghiệm thu release vẫn chưa xác minh; không gắn VIE1934/Public Domain cho PDF hiện tại.

## Tạo upload key nếu chưa có

Android Studio → Build → Generate Signed App Bundle or APK → Android App Bundle → module app → Create new. Lưu keystore ở thư mục riêng ngoài repository; đặt alias riêng cho Ngôi lời, mật khẩu mạnh và thời hạn ít nhất25năm. Điền thông tin certificate đúng thực tế, không bịa chủ thể. Giữ backup mã hóa ở nơi an toàn; không gửi key/mật khẩu vào chat hoặc commit. Khi chưa có Android Studio, cần lựa chọn cách tạo khóa cục bộ trước, không tự tải/cài công cụ ngoài phạm vi.

Theo [Google về ký ứng dụng](https://developer.android.com/studio/publish/app-signing), AAB được ký bằng upload key; Play App Signing dùng app-signing key để ký APK phân phối. Đây là hai vai trò khác nhau.

## Build ký cục bộ sau khi có đầu vào

Thiết lập JDK/Android SDK/cache theo handover; keytool, jarsigner và Python3.10+ có trên PATH. Wrapper hiện sử dụng Gradle/cache local của workspace, chế độ offline; môi trường mới cần chuẩn bị công cụ/cache trước. Chạy trong PowerShell tương tác, không bật transcript/log biến môi trường:

```powershell
# Thay đường dẫn/alias bằng khóa thật ở ngoài repository.
# Code1 CHỈ dùng nếu Console chưa có versionCode này.
./scripts/release/build_upload_bundle.ps1 -Keystore '<duong-dan-key-ngoai-repo>' -KeyAlias '<alias>' -VersionCode 1 -VersionName '1.0.0'
```

Script hỏi riêng store password và key password. AAB được copy sang artifacts/android/upload/<run>/ sau khi kiểm chữ ký/corpus. Không lưu keystore/password, không upload. Đối chiếu SHA256 certificate với upload certificate Console trước khi dùng; verifier chỉ nhận biết khóa debug đã biết, không tự nhận diện mọi khóa thử nghiệm.

Sau khi ký: kiểm package/version/target/permissions qua bundletool hoặc Console, sinh APKs từ chính AAB và kiểm trên thiết bị, R8/offline/save/search/lifecycle/accessibility/16KB. Build thành công chưa phải nghiệm thu đầy đủ. Lưu mapping R8 theo đúng run. Không lấy test runtime cũ làm test cho file mới.

## Lộ trình tài khoản Personal

Internal testing trước để kiểm cài qua Play. Với Personal mới, Closed testing cần ít nhất12người opted-in liên tục14ngày rồi xin Production access; không chỉ tạo danh sách email hoặc dùng Internal thay thế. [Yêu cầu Google](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en). Chủ dự án tuyển tester; agent chưa gửi lời mời hoặc tạo track.

Git branch/status vẫn unavailable vì workspace không có metadata .git truy cập được; không init/commit/push. Bước tiếp theo là bổ sung URL/key/code rồi hoàn thiện và kiểm chính AAB ký. Không cần thay đổi donate trong đợt này.

## Lấy URL Privacy Policy trên Console

Mở ứng dụng → Monitor and improve → Policy and programs → App content → Privacy Policy → Manage (hoặc Start declaration nếu chưa khai báo). Sao chép ô URL. Console lưu URL do nhà phát triển nhập, không tạo hoặc host trang chính sách. Nếu ô trống, cần host bản chính sách đã duyệt ở URL công khai trước, không coi HTML local là URL dùng được. [Hướng dẫn Google](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en).

## Tạo khóa bằng JDK hiện có nếu không dùng Android Studio

Chủ dự án chạy tương tác trên máy; lệnh này không được agent thực thi và ví dụ đường dẫn có thể thay đổi. Giữ thư mục ngoài repository. Nếu file đã tồn tại, không ghi đè, kiểm tra khóa có sẵn trước. Mật khẩu nhập ở prompt của keytool, không đưa vào tham số hoặc chat. Dùng JKS để có thể quản lý store/key password riêng; nếu dùng cùng mật khẩu, nhập lại cùng giá trị khi wrapper hỏi.

```powershell
New-Item -ItemType Directory -Path 'D:/BibleApp-Keys'
keytool -genkeypair -v -keystore 'D:/BibleApp-Keys/ngoi-loi-upload.jks' -storetype JKS -alias ngoi-loi-upload -keyalg RSA -keysize 2048 -validity 10000
```

Điền thông tin certificate thật theo prompt, giữ file và mật khẩu trong backup riêng an toàn. Sau đó cung cấp đường dẫn/alias, không gửi mật khẩu. Có thể xuất certificate công khai khi đăng ký upload key, không gửi private keystore.
