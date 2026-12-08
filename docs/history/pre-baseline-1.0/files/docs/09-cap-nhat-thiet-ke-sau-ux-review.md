# Cập nhật thiết kế sau đánh giá UX

Ngày: 25/10/2026. Phạm vi: sửa prototype Ngôi lời: Bible Kinh Thánh theo [báo cáo đánh giá](08-danh-gia-ux-va-do-phu-requirements.md), giữ nguyên các chức năng MVP.

## Phạm vi thay đổi

- Chữ giao diện phụ lớn hơn, vùng chạm tối thiểu 48 px trong bản web thử; lưới số đổi số cột trên màn hẹp.
- Thu gọn header và tiêu đề đọc; giữ bộ chọn đoạn, chỉnh chữ và chuyển chương.
- Chính văn có semantics đoạn văn và có thể chọn chữ; hành động lưu có nút rõ và gợi ý ngắn.
- Giữ truy vấn khi sửa, lời gợi ý tìm kiếm theo trạng thái, một nút xóa và làm nổi từ khớp.
- Cải thiện lưu lỗi/thử lại, alias minh họa, thông tin nguồn trung thực, quản lý focus và chiều cao trang review.

Đây là bản sửa prototype, không biến bộ dữ liệu mẫu thành chính văn đã được duyệt hoặc chứng nhận một ứng dụng mobile phát hành.

Các tên viết tắt trong bản thử chỉ minh họa cơ chế tìm và xử lý trường hợp mơ hồ; không được coi là danh mục alias đã biên tập cho mọi sách/bản dịch. Thanh trượt đến 40 px giúp thử chữ đọc lớn, không thay thế kiểm thử font hệ thống 200% trên thiết bị thật.

## Kiểm chứng

**Bản cuối đạt 20 nhóm kiểm tra chức năng/giao diện và 4 nhóm kiểm tra lỗi lưu trữ/thử lại**, không có lỗi JavaScript. Hai báo cáo cùng khớp SHA-256 `6200752a052a11c71fcec1ad03b363a335ef5552b7f78de750a0d64e221da6e8` của `prototype.html`.

- [Kiểm tra chức năng và giao diện](../design/prototype-qa.json): giữ vị trí đọc/tìm kiếm, alias, truy vấn, theme, paragraph semantics, modal/focus, dữ liệu nguồn và vùng chạm.
- [Kiểm tra lỗi lưu](../design/prototype-failure-qa.json): ghi bị chặn không báo thành công, không làm mất dấu trang đã có; thử lại ghi đúng thay đổi. Fault injection chỉ thực hiện trong browser headless riêng, không thay dữ liệu trong trình duyệt người dùng.
- Các viewport 320 × 640, 360 × 640, 390 × 844 và 736 × 1100 không tràn ngang; thanh tab dưới nằm trong viewport. Chữ đọc đến 40 px không làm mất điều khiển. Không dùng các kết quả này để chứng nhận accessibility native.
- Đã tải bản mới vào trình duyệt đang mở: khung điện thoại thích ứng chiều cao, thanh điều hướng nhìn thấy, cỡ chữ 24 px và vị trí đọc đang lưu vẫn được giữ.

## Đối chiếu các điểm của báo cáo

| ID | Kết quả bản sửa |
|---|---|
| UX-01 | Đã sửa: ghi có kết quả, transaction không thay trạng thái/dữ liệu đã lưu khi lỗi; thông báo và Thử lại; 4 nhóm fault-injection đạt |
| UX-02 | Chưa đồng bộ Figma vì quota và phiên editor Guest; giữ trạng thái chờ, có script sửa và bằng chứng; ô số HTML đạt vùng chạm |
| UX-03 | Đã tăng chữ UI phụ và nhãn tab; nhãn kiểm tra 12 px, điều khiển chính có vùng chạm từ 48 px |
| UX-04 | Đã thu gọn header/toolbar, bỏ lặp tên sách và dùng tiêu đề đoạn thật từ nguồn |
| UX-05 | Đã thêm Lưu câu rõ ràng, gợi ý có thể ẩn; giữ chạm câu cho pointer và luồng chọn câu cho keyboard |
| UX-06 | Đã tách Sửa truy vấn và Xóa truy vấn; sửa giữ chữ/focus |
| UX-07 | Đã viết lời gợi ý theo trạng thái không dấu và tô từ khớp an toàn trong kết quả |
| UX-08 | Đã minh họa alias STK/TT/Gi/Genesis/John và lựa chọn khi G mơ hồ; vẫn cần biên tập danh mục đầy đủ trước phát hành |
| UX-09 | Đã thay placeholder chung chung bằng dữ kiện nguồn thật và trạng thái đang thẩm định; không tự tạo tên bản dịch/quyền chưa có |
| UX-10 | Đã chuyển chính văn thành paragraph selectable, modal khóa nền và trả focus; chưa chứng nhận TalkBack/VoiceOver native |
| UX-11 | Đã tắt nút xóa native trùng lặp và giữ một nút xóa có nhãn |
| UX-12 | Đã cho khung preview thích ứng chiều cao; kiểm tra màn thấp đạt, không thu nhỏ chữ để vừa khung |

## Phần Figma

Đã thử lại đúng một lần sửa ô số bằng kết nối đang xác thực; công cụ từ chối do hạn mức Starter trước khi chạy. Fallback giao diện mở được file nhưng ở phiên Guest, chưa có quyền chỉnh sửa. Không đổi tài khoản, quyền chia sẻ hoặc gói trả phí. Xem [nhật ký thử đồng bộ](../design/figma-revision-attempt.json) và [trạng thái handoff](../design/figma-handoff.json).

Bản Figma native chưa được đồng bộ với bản sửa web. Các sửa đổi phải áp dụng và kiểm tra lại trên canvas trước khi đánh dấu Figma hoàn tất; không coi số lượng frame/reaction là bằng chứng thay thế.

## Các điều kiện trước phát hành vẫn còn mở

- Tên/phiên bản ấn bản, người duyệt và quyền phân phối nội dung.
- Hiệu đính dữ liệu toàn bộ, xử lý ngoại lệ còn lại của chuyển PDF.
- Offline trên thiết bị thật, vòng đời/nâng cấp ứng dụng, gói hỏng và khôi phục.
- Font hệ thống 200%, trình đọc màn hình native và thử với người dùng cuối.

Các điều kiện này được giữ trong requirements và không được đánh dấu hoàn thành chỉ vì giao diện đã có trạng thái minh họa.
