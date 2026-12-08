# Chính sách version — D-21 / CHG-008

Ngày26/10/2026. Nguồn: PO yêu cầu giữ nguyên phiên bản phát triển đến khi publish Google Play thành công, và bắt đầu phiên bản phát hành ở mức thấp nhất phù hợp quy định. Chính sách có hiệu lực cho source mới; APK cũ giữ nguyên, chưa build/publish bản mới.

## Phân biệt hai giá trị

`versionName` là chuỗi hiển thị cho người dùng; `versionCode` là số nguyên dương Android/Google Play dùng nhận diện bản cập nhật. Google không bắt buộc Semantic Versioning hoặc một tên nhỏ nhất như1.0.0. Quy ước0.x biểu thị đang phát triển là lựa chọn dự án trước đây, không phải yêu cầu của Google. Theo [Android Developers](https://developer.android.com/studio/publish/versioning), mã tối đa là2100000000, thông thường bắt đầu1, và bản cập nhật dùng mã lớn hơn; không upload lại mã đã dùng cho artifact khác. [Play Console Help](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en) cũng mô tả tăng mã theo update. Nguồn được kiểm tra26/10/2026; phải kiểm tra lại trước upload thực tế.

## Quy tắc áp dụng

| Loại | versionName | versionCode | Quy tắc |
|---|---|---|---|
| Phát triển cài APK cục bộ | **0.1.0-dev**, cố định | **5**, giữ giá trị phát triển hiện tại | Không tăng version mỗi task/sửa lỗi. Ngày giờ build và SHA-256 phân biệt artifacts; không ghi đè evidence/build cũ |
| Store đầu tiên, chưa upload | **1.0.0**, quy ước khởi đầu chính thức của dự án | **1** nếu chưa dùng trên Play Console của package production | Tên1.0.0 là lựa chọn dự án, không phải minimum Google bắt buộc. Chưa có truy cập Console để xác nhận mã đã dùng |
| Store có artifact mới thay bản đã upload | Có thể vẫn **1.0.0** trước lần publish đầu tiên thành công | Mã chưa dùng, lớn hơn mã trước theo trạng thái Console | Quy tắc Google áp dụng cả testing tracks; không cố giữ code1 nếu đã tiêu thụ bởi artifact khác |

Không đổi tên phát triển sau mỗi build. Sau publish đầu tiên, lần thay đổi version tiếp theo phải theo release record/PO, không tự tăng theo task. Testing tracks có thể dùng1.0.0 với code1,2,…; khi promote nguyên artifact từ test sang production giữ nguyên code của artifact đó. Version phát triển local và version store thuộc package khác nhau: debug hiện là `vn.ngoiloibible.app.sample`, production cấu hình hiện là `vn.ngoiloibible.app` (identity/signing phát hành còn chờ xác nhận). Do đó code5 của APK debug không ngăn production mới bắt đầu code1. Không đổi package để né mã đã upload.

## Cấu hình và bàn giao

`app/build.gradle.kts` mặc định name0.1.0/code5; debug thêm-dev. Overrides `-PappVersionName`/`-PappVersionCode` chỉ dùng khi chuẩn bị store artifact được cho phép. Khi đủ điều kiện phát hành đầu tiên: đặt `-PappVersionName=1.0.0 -PappVersionCode=1` nếu Console xác nhận code1 chưa dùng. Release guard hiện vẫn chặn corpus chưa duyệt/quyền; không bỏ guard hoặc upload trong task này. Debug mặc định đã compile/build thành0.1.0-dev/code5 trong run [latest APK](../06-quality/latest-apk.md); store overrides chưa chạy, không có AAB/publish.

Lưu mỗi bản build trong thư mục run riêng, kèm versionName/versionCode/package/build timestamp/SHA-256/source snapshot hoặc Git commit khi có. Giữ nguyên tên/hashes0.1–0.4 lịch sử trong report cũ; chúng không đổi thành0.1.0-dev hồi tố. Baseline yêu cầu NL-REQ-1.1 và revision tài liệu độc lập với app version; chính sách cố định app version không cấm version tài liệu hoặc contentRevision phục vụ truy vết.
