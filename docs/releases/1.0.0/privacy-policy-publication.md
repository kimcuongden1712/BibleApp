# URL chính sách — tích hợp và phần còn cần hoàn thiện

29/10/2026, docs1.1.12. Tiếp tục D-29/CHG-015: PO cung cấp [URL Google Sites](https://sites.google.com/view/dev7jobs-ngoi-loi/home) để hoàn thiện gói phát hành. Không thay corpus, quyền, version hoặc thêm donate.

## Quan sát thực tế

Trang Google Sites mở và đọc được qua in-app browser, không hiển thị yêu cầu đăng nhập. Công cụ web trả lỗi truy cập và HTTP từ môi trường shell bị hạn chế; không kết luận website hỏng từ hai lỗi công cụ này. Chưa kiểm cửa sổ ẩn danh, mọi quốc gia hoặc thiết bị Android thật. Không chỉnh/sửa/publish trang Google Sites từ agent.

Trang có tên app, Dev7Jobs, email hỗ trợ, dữ liệu cục bộ và hành vi góp ý đúng hướng D-27. Tuy nhiên mục3 còn ghi: “Thời hạn giữ thư hỗ trợ và quy trình xóa thư: đang chờ chủ vận hành xác nhận; chưa công bố một thời hạn cụ thể.” Mục8 ghi: “Bản dự thảo hiện tại chưa có ngày hiệu lực.” Không ghi chính sách đã được duyệt hoặc sẵn sàng submission khi còn các đoạn này. Cần PO chọn retention và ngày hiệu lực rồi cập nhật trang, không tự áp đặt12tháng/30ngày từ đề xuất cũ.

## Triển khai trong app

Cài đặt → Dữ liệu cá nhân → nút “Chính sách quyền riêng tư (mở trình duyệt)”. Mở đúng URL do PO cung cấp qua trình duyệt bên ngoài, không nhúng WebView/SDK/permission INTERNET. Trường hợp không có trình duyệt: thông báo thay vì crash. Góp ý/Về Ngôi lời không tự mở link. Không tải nội dung chính sách khi người dùng chưa chạm nút; app vẫn đọc offline, trang web cần mạng.

Đã compile/lint theo [report](../../../reports/releases/20261029-policy-link/summary.json). Chưa chạy thiết bị với delta này; AAB unsigned1.0.0/code1 ở task trước chưa chứa liên kết mới. Không dùng36test cũ làm bằng chứng link mới đạt. Sau policy/key hoàn thiện cần build ký và kiểm chính artifact mới.

## Việc tiếp theo

PO xác nhận retention/ngày hiệu lực và cập nhật trang. Sau đó đối chiếu local policy source với bản công khai và bỏ trạng thái draft khi có bằng chứng; hiện vẫn giữ draft gốc. PO tạo upload key ngoài repo theo [hướng dẫn ký](upload-signing.md); mật khẩu nhập local, không chat. Kiểm mở link/back/offline/no-browser trên bản mới trước upload; Content rights và nghiệm thu release còn riêng.

## Cập nhật xác nhận của PO — docs1.1.13

PO xác nhận giữ thư tối đa12tháng và nhận yêu cầu xóa qua email hỗ trợ; ngày hiệu lực/cập nhật29/10/2026. Bản nguồn privacy-policy.vi.md và HTML local đã cập nhật. Đoạn giữ thư tính từ ngày nhận để diễn đạt thời hạn vận hành rõ; không thêm SLA phản hồi/xóa30ngày. Chưa sửa hoặc kiểm lại bản public sau xác nhận; nhận xét về draft phía trên là quan sát trước đó. [Evidence](../../../reports/releases/20261029-policy-confirmed/summary.json). Owner báo đã tạo keystore, chưa kiểm file/certificate hoặc tạo AAB ký.

## Kiểm sau khi PO xuất bản lại — 29/10/2026

Đã mở lại URL trong IAB và đọc nội dung bên trong Google Sites embed: ngày hiệu lực/cập nhật29/10/2026, retention tối đa12tháng từ ngày nhận, yêu cầu xóa qua email hỗ trợ và mục8 đã cập nhật; không còn hai placeholder quan sát trước. Không có yêu cầu đăng nhập hiển thị; chưa kiểm ẩn danh/toàn cầu. [Evidence](../../../reports/releases/20261029-policy-published/summary.json). Website do PO xuất bản; agent chỉ đọc. Không suy ra đã duyệt toàn bộ release hoặc chữ ký AAB.
