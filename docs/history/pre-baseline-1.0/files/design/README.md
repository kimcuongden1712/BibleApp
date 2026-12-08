# Ngôi lời: Bible Kinh Thánh — Mobile mockup

Ngày thiết kế: 25/10/2026. Hướng thị giác: nền giấy ấm, xanh rừng, chính văn serif và giao diện gọn để ưu tiên việc đọc.

**Prototype hiện tại: v0.3.** Đã bỏ Nguồn Kinh Thánh trong Cài đặt, thêm Góp ý, thay footer bằng câu Kinh Thánh ngẫu nhiên có địa chỉ và bỏ dòng trạng thái trong hộp chọn câu. Kết quả 25 nhóm kiểm tra chính + 4 nhóm kiểm tra lỗi lưu đạt; xem [thay đổi Cài đặt và Góp ý](../docs/10-cai-dat-gop-y-va-cau-kinh.md), cùng [nhật ký sửa UX trước đó](../docs/09-cap-nhat-thiet-ke-sau-ux-review.md). File Figma native vẫn chờ đồng bộ do hạn mức công cụ và phiên editor Guest.

## Mở bản thiết kế

- [File Figma native](https://www.figma.com/design/HEP1h675BGTd6rVhVtn4H4): có 22 frame, layer text/vector, component và 477 reaction đã commit. Còn lỗi co hẹp ô số chương/câu và chưa qua QA cuối do hạn mức công cụ Figma Starter. Trạng thái thực tế: [figma-handoff.json](figma-handoff.json).
- [Prototype tương tác](prototype.html): mở trên trình duyệt để bấm thử đọc, chọn đoạn, tìm kiếm, lưu dấu trang và đổi hiển thị. Tệp dùng tài nguyên cục bộ, không gọi API hoặc gửi dữ liệu đọc ra ngoài.
- [Tổng quan 8 màn hình](mockup-overview.png), cùng [đặc tả UX và handoff](../docs/07-thiet-ke-ux-va-handoff.md).
- [Design tokens](tokens.json), [kiểm tra prototype](prototype-qa.json) và [kiểm tra lỗi lưu/thử lại](prototype-failure-qa.json).
- [Đánh giá UI/UX và đối chiếu requirements](../docs/08-danh-gia-ux-va-do-phu-requirements.md): các luồng đã có, vấn đề cần sửa và điều kiện chưa nghiệm thu.

## Phạm vi

Tám trạng thái chính: Đọc sáng, Chọn đoạn, Tìm kiếm, Đã lưu, Hiển thị, Đọc tối, Không có kết quả và Cài đặt; bổ sung form Góp ý và xem trước góp ý. Bộ chọn có ba bước sách → chương → câu. Có thể chạm câu hoặc dùng nút Lưu câu để mở hành động Lưu dấu trang. Chính văn là đoạn văn chọn được. Góp ý là luồng mẫu, chưa kết nối dịch vụ tiếp nhận; không gửi dữ liệu ra ngoài. Ghi chú, audio, micro, tài khoản và kế hoạch đọc chưa nằm trong thiết kế MVP.

Prototype là công cụ review giao diện, không phải bản ứng dụng Android/iOS. Tương tác HTML hoạt động thật trên bộ dữ liệu mẫu; Figma dùng các màn hình và liên kết được dựng sẵn để thử luồng.

Nội dung minh họa lấy từ PDF đã cung cấp: Sáng Thế Ký 1–2, Thi Thiên 23 và Giăng 1, tổng cộng 113 câu mẫu. Dữ liệu có trạng thái `prototype_only_unreviewed`, chưa được hiệu đính thành chính văn phát hành. Không gán tên bản dịch chính thức. Khi chọn đoạn ngoài bốn chương mẫu, prototype giải thích giới hạn và không mở đoạn thay thế.

## Kịch bản review

1. Từ Đọc, mở tên sách/chương → Sáng Thế Ký → chương 2 → câu 4.
2. Chạm câu 4 → Lưu dấu trang → mở Đã lưu → mở lại đúng câu.
3. Tìm `ban dau`; thử `Giăng 1:1`; thử địa chỉ sai `Sáng Thế Ký 999:1` và truy vấn không có kết quả.
4. Mở Aa hoặc Cài đặt → Hiển thị; đổi cỡ chữ, chọn Tối rồi Xong; mở lại để kiểm tra trạng thái.
5. Trong Cài đặt, xem dữ liệu cá nhân; thử hủy xóa trước khi xác nhận xóa và xem trạng thái Đã lưu rỗng.

Bộ chọn “Màn hình” phía ngoài điện thoại dùng để review nhanh các trạng thái; không phải một phần giao diện sản phẩm. Dấu trang mẫu và cài đặt của HTML được lưu trong vùng trình duyệt của prototype, tách biệt với dữ liệu PDF gốc.

## Tái lập bản mẫu

Chạy `scripts/build_prototype.py` bằng Python để dựng lại từ `prototype-fragment.html`, `prototype-app.js` và dữ liệu. Script chép thư viện icon Lucide có giấy phép kèm theo vào `assets/`; không cần cài phụ thuộc qua mạng. `scripts/verify_prototype.cjs` kiểm tra các luồng chính và xuất tám ảnh màn hình bằng Chrome/Playwright; `scripts/verify_prototype_failures.cjs` kiểm tra lưu thất bại trong browser riêng.

Đã kiểm tra viewport 320 × 640, 360 × 640, 390 × 844 và 736 × 1100 px; không tràn ngang, thanh tab dưới trong khung. Những kiểm tra này không thay thế kiểm thử trên thiết bị mobile thật, trình đọc màn hình native hoặc nghiệm thu chính văn.
