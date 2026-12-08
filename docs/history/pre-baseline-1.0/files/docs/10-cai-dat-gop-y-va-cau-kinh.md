# Cài đặt, Góp ý và câu Kinh Thánh

Phiên bản prototype 0.3 — 25/10/2026. Thay đổi theo yêu cầu trực tiếp của chủ dự án, sau bản sửa UX 0.2.

## Thiết kế đã cập nhật

- Bỏ mục **Nguồn Kinh Thánh** trong Cài đặt và luồng mở trang nguồn từ mục này.
- Thêm **Góp ý** trong Cài đặt. Form có loại góp ý (cải tiến, báo lỗi, nội dung Kinh Thánh), nội dung bắt buộc 10–2.000 ký tự và email nhận phản hồi không bắt buộc.
- Giữ nội dung đang soạn khi đóng/mở lại trong cùng phiên. Email và nội dung góp ý không ghi vào localStorage; tải lại trang sẽ xóa bản soạn của prototype.
- Nút **Gửi góp ý** trong prototype mở bản xem trước, ghi rõ **“Bản mẫu: góp ý chưa được gửi.”** Cho phép chỉnh sửa hoặc đóng. Chưa cấu hình địa chỉ hoặc API tiếp nhận nên không giả lập việc gửi thành công và không gửi dữ liệu ra ngoài.
- Footer Cài đặt thay phần tên/tagline bằng **nguyên văn một câu Kinh Thánh cùng tên sách, chương và số câu**. Chọn ngẫu nhiên từ 113 câu trong dữ liệu mẫu mỗi lần ứng dụng được tải; giữ ổn định khi chuyển tab, đổi hiển thị hoặc mở lại Cài đặt trong phiên đó.
- Hộp xem/lưu câu trong màn Đọc giữ địa chỉ và chính văn, bỏ dòng **“Kinh Thánh tiếng Việt · Bản nội dung đang thẩm định”**.

Các yêu cầu thẩm định chính văn và quyền phân phối vẫn được quản lý trong tài liệu dữ liệu. Việc bỏ một mục hoặc dòng giao diện không xác nhận nội dung đã đủ điều kiện phát hành.

## Kiểm chứng

**25 nhóm kiểm tra chính và 4 nhóm kiểm tra lỗi lưu đạt**, không có lỗi JavaScript. Hai báo cáo khớp bản HTML có SHA-256 `c8a2240f70c77e93929faa6b3452b10f8e79e6c796a71030a91dc513a985299c`.

- Footer khớp nguyên văn và địa chỉ trong dữ liệu nguồn; những lượt chọn ngẫu nhiên khác nhau có thể trả về các câu khác nhau.
- Form kiểm tra độ dài và email, cho phép không nhập email, giữ bản soạn và hiển thị nội dung nhập như văn bản thuần.
- Màn 320 × 640 và 390 × 844 không tràn ngang; nút gửi nằm trong vùng nhìn thấy, chiều cao ít nhất 48 px.
- Hộp câu đã bỏ dòng trạng thái; lưu dấu trang và các kiểm tra hồi quy vẫn đạt.

Xem [báo cáo chức năng](../design/prototype-qa.json), [báo cáo lỗi lưu](../design/prototype-failure-qa.json), [form góp ý](../design/screens/09-feedback.png) và [xem trước góp ý](../design/screens/10-feedback-preview.png).

## Khi triển khai gửi thật

Cần cấu hình nơi nhận góp ý và kết nối dịch vụ gửi. Ứng dụng chỉ hiển thị thành công sau khi dịch vụ xác nhận; khi mất mạng hoặc gửi lỗi phải giữ nội dung và cho thử lại. Email tiếp tục là tùy chọn. Đây là phần triển khai tiếp theo, chưa được nghiệm thu qua prototype.

Bản HTML đã cập nhật; Figma native vẫn ở trạng thái chờ đồng bộ như [handoff](../design/figma-handoff.json).
