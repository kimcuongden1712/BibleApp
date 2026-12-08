# Tên ứng dụng Ngôi lời và metadata trên kho

Phiên bản 0.4 | Cập nhật: 24/10/2026 | Tên chính thức đã được chủ dự án xác nhận

## 1. Quyết định của chủ dự án

Ngày 24/10/2026, chủ dự án xác nhận sử dụng tên chính thức **“Ngôi lời: Bible Kinh Thánh”**. Giữ nguyên cách viết này trong tên hiển thị và tài liệu dự án. Thương hiệu ngắn là **Ngôi lời**; tên có cả từ tiếng Anh và tiếng Việt theo lựa chọn của chủ dự án. Khả năng offline được thể hiện trong phụ đề/mô tả.

Tên thương hiệu này thay thế đề xuất trước đây. Chưa đăng ký tên, tên miền, tài khoản mạng xã hội hoặc định danh ứng dụng.

| Cách dùng | Nội dung | Ký tự NFC | Trạng thái |
|---|---|---:|---|
| Thương hiệu | Ngôi lời | 8 | Đã được chủ dự án lựa chọn |
| Tên chính thức / tên hiển thị trên kho | Ngôi lời: Bible Kinh Thánh | 26 | Đã được chủ dự án xác nhận |

## 2. Giới hạn cần áp dụng

Tên chính thức có **26 ký tự**, nằm trong giới hạn **30 ký tự** của App Store và Google Play. Giữ “Bible Kinh Thánh” trong tên, còn “offline” trong subtitle hoặc mô tả ngắn. [Apple: App information](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information/), [Google Play: Create and set up your app](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en).

Tên ban đầu có thêm “Offline” dài 34 ký tự đã được thay bằng tên chính thức trên sau khi chủ dự án xác nhận. Chưa có yêu cầu xây website hoặc mua tên miền trong MVP mobile.

## 3. Metadata mẫu cho MVP

| Nền tảng | Trường | Nội dung mẫu | Ký tự / giới hạn |
|---|---|---|---:|
| Apple App Store | App name | Ngôi lời: Bible Kinh Thánh | 26 / 30 |
| Apple App Store | Subtitle | Đọc offline, tìm câu nhanh | 26 / 30 |
| Google Play | App name | Ngôi lời: Bible Kinh Thánh | 26 / 30 |
| Google Play | Short description | Đọc Bible, Kinh Thánh tiếng Việt offline, tìm câu và lưu dấu trang. | 67 / 80 |

Đã đếm ký tự Unicode sau chuẩn hóa NFC, gồm dấu câu và khoảng trắng. Kiểm tra lại bộ đếm trong console trước khi nộp. Giới hạn subtitle theo [Apple: Creating Your Product Page](https://developer.apple.com/app-store/product-page/); giới hạn mô tả ngắn theo [Google Play: Create and set up your app](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en).

Mô tả nội dung dự kiến:

> Ngôi lời giúp bạn đọc Bible — Kinh Thánh tiếng Việt — thuận tiện ngay cả khi không có mạng.
>
> Chọn sách, chương và câu cần đọc. Tìm câu theo địa chỉ hoặc từ khóa. Tiếp tục vị trí đọc gần nhất, điều chỉnh cỡ chữ và chọn giao diện sáng hoặc tối. Lưu dấu trang để mở lại đoạn quan tâm.
>
> Thông tin bản dịch và nguồn được hiển thị trong ứng dụng.

Chỉ sử dụng metadata khi bản phát hành đáp ứng đúng chức năng. “Bible” là từ mô tả chủ đề bằng tiếng Anh, không có nghĩa MVP đã hỗ trợ nội dung Kinh Thánh tiếng Anh. Nội dung đầu vào hiện tại là PDF tiếng Việt; tên/phiên bản bản dịch vẫn cần xác minh. Giọng nói, audio và kế hoạch đọc là hướng sau MVP, chưa dùng để quảng bá bản đầu.

## 4. Nhận định PO về khả năng tìm kiếm

Việc giữ cả “Bible” và “Kinh Thánh” phù hợp ý định nhận diện song ngữ của chủ dự án. Đây là giả thuyết để kiểm chứng; chưa có dữ liệu chứng minh riêng việc thêm “Bible” sẽ làm tăng thứ hạng hoặc lượt cài.

ASO là tối ưu trang trên kho ứng dụng; SEO là khả năng tìm thấy trang web qua công cụ tìm kiếm. Tên rõ công dụng giúp người xem hiểu sản phẩm, nhưng không đủ để hứa một vị trí tìm kiếm. Apple khuyến nghị tên đơn giản, dễ nhớ, dễ viết và có nét riêng. Google yêu cầu metadata phản ánh đúng chức năng, tránh từ khóa lặp hoặc không liên quan. [Apple: Creating Your Product Page](https://developer.apple.com/app-store/product-page/), [Google: Metadata](https://support.google.com/googleplay/android-developer/answer/9898842?hl=en-GB).

Các nhóm truy vấn cần theo dõi khi có dữ liệu thực tế: “Ngôi lời”, “Ngoi Loi”, “Bible”, “Kinh Thánh tiếng Việt”, “đọc Kinh Thánh offline”. Đây là ý định tìm kiếm suy ra từ sản phẩm, chưa có số liệu lượng tìm kiếm. Không nhồi biến thể có/không dấu vào tên hoặc lặp từ trong mô tả.

Nếu sau này có trang giới thiệu, sử dụng tên chính thức **Ngôi lời: Bible Kinh Thánh**, với nội dung mô tả rõ ứng dụng đọc tiếng Việt offline. SEO web chưa thuộc phạm vi triển khai hiện tại.

## 5. Kiểm tra sơ bộ tên trùng

Ngày 24/10/2026, đã tìm công khai các cụm “Ngôi lời” và “Ngoi Loi” trên các miền `apps.apple.com` và `play.google.com`. Chưa thấy listing có tên trùng nguyên cụm trong các kết quả được xem. Các kết quả có thể chỉ khớp từ trong mô tả; không coi đó là listing trùng tên.

Đây là kiểm tra qua chỉ mục web, chưa phải xác nhận tên khả dụng trong App Store Connect/Play Console, chưa xác minh đầy đủ kết quả trong kho tại Việt Nam và chưa tra cứu nhãn hiệu. Trước phát hành cần kiểm tra trực tiếp tên đã chọn trong kho và tài khoản nhà phát triển. Chưa đặt chỗ, đăng ký hoặc mua tên nào.

## 6. Cách đánh giá sau khi có bản thử

Giữ thương hiệu Ngôi lời trong khảo sát. Kiểm tra người đọc có nhớ và gõ đúng tên, hiểu nội dung là tiếng Việt, nhận biết khả năng offline qua metadata và tìm được đúng app trong kho hay không. Đánh giá trên tác vụ thực tế và số liệu console khi có; chưa có kết quả thử nghiệm tên.

Quyết định tên đã hoàn tất: **Ngôi lời: Bible Kinh Thánh**. Phụ đề và mô tả trong tài liệu vẫn là bản mẫu để hoàn thiện theo bản phát hành. Việc xác nhận tên bởi chủ dự án không đồng nghĩa đã đăng ký hoặc xác minh khả dụng trên kho.
