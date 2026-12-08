# ADR-001 — Nền tảng Android native

Ghi nhận: 26/10/2026. Trạng thái: **Accepted — quyết định triển khai của coding agent trong nhiệm vụ viết code được chủ dự án giao**, không phải lời xác nhận PO đã chọn từng thư viện từ trước. Baseline sản phẩm giữ NL-REQ-1.0.

## Bối cảnh

MVP chỉ dành Android, đọc offline và tiếp cận theo nền tảng; chưa có source native. Máy hiện tại có JDK 25 và chưa có SDK lúc bắt đầu. Không có nhu cầu iOS đã chọn để buộc dùng framework đa nền tảng.

## Quyết định

- Kotlin với Jetpack Compose/Material 3; module `core` thuần JVM chứa model/tìm kiếm, module `app` chứa Android/UI/persistence.
- Gradle 9.1.0, Android Gradle Plugin 9.0.1, Kotlin/Compose compiler 2.2.10; AGP dùng built-in Kotlin. Compose BOM 2025.09.01, Activity 1.11.0, Lifecycle 2.9.4 được pin để tạo một cấu hình ổn định có thể tái lập; không tuyên bố là các phiên bản mới nhất.
- minSdk 26, compileSdk/targetSdk 36; JVM bytecode 17. Min SDK là lựa chọn kỹ thuật ban đầu, cần đối chiếu thiết bị người dùng khi pilot.
- Application ID phát triển `vn.ngoiloibible.app.sample`, version `0.1.0-sample`; không đại diện định danh nhà phát hành đã đăng ký. Chốt public identity/signing trước phát hành.
- SDK và Gradle cache nằm trong `.tooling/` bị Git ignore; `local.properties` chỉ là cấu hình máy. Wrapper và dependency lockfile thuộc project. Không chép đường dẫn máy vào mã app.

## Phương án và hệ quả

Compose phù hợp UI state và native accessibility, giảm cầu nối WebView cho một sản phẩm Android. Flutter/React Native chưa được chọn do iOS ngoài scope và không có codebase cần dùng lại. Không dùng HTML prototype làm native container hoặc coi Figma là code.

Core có thể kiểm thử JVM không cần SDK qua `-PcoreOnly=true`. Bản phát triển dùng fixture debug; source và build thật vẫn phải kiểm chứng, không lấy report browser thay Android.

## Nguồn tương thích

[AGP 9.0 compatibility/built-in Kotlin](https://developer.android.com/build/releases/agp-9-0-0-release-notes), [Gradle 9.1 hỗ trợ Java 25](https://docs.gradle.org/9.1.0/release-notes.html), [Compose compiler setup](https://developer.android.com/develop/ui/compose/compiler). Chủ dự án đã đồng ý điều khoản và cho phép cài Android SDK để build trong phiên làm việc này. Chỉ tải công cụ từ nguồn chính thức; không cài Android Studio hoặc thay thiết lập hệ thống để viết app.

Kết quả build/test thực tế được ghi riêng trong [báo cáo phase Android](../06-quality/android-foundation.md); ADR này không tự tuyên bố các kiểm thử đã đạt.
