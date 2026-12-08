# Ngôi lời: Bible Kinh Thánh

Bộ tài liệu sản phẩm và thiết kế, phiên bản 0.5 — ngày 25/10/2026.

**Trạng thái: chủ dự án đã chấp nhận yêu cầu làm cơ sở thiết kế prototype ngày 25/10/2026.** Ứng dụng phục vụ người Việt đọc/học cá nhân, ưu tiên đọc hằng ngày offline, đơn giản và ra mắt sớm để lấy phản hồi. Nguồn đầu vào là `D:\BB.pdf`, chuyển sang text một lần. Nền tảng cần ưu tiên chi phí phát hành thấp và quy trình thuận tiện; các thông tin nguồn/quyền sử dụng còn mở vẫn được theo dõi trong tài liệu.

**Tên chính thức đã chốt: Ngôi lời: Bible Kinh Thánh** (26 ký tự), được chủ dự án xác nhận ngày 24/10/2026. Thương hiệu ngắn: **Ngôi lời**. Khả năng offline được thể hiện trong phụ đề/mô tả. Xem [quyết định tên và metadata](docs/05-ten-ung-dung-va-aso.md).

| Tài liệu | Mục đích |
|---|---|
| [Yêu cầu sản phẩm](docs/01-yeu-cau-san-pham.md) | Tầm nhìn, phạm vi MVP, yêu cầu chức năng, quy tắc nghiệp vụ, chất lượng và rủi ro |
| [Kế hoạch khảo sát](docs/02-khao-sat-va-quyet-dinh.md) | Câu hỏi discovery, cách phỏng vấn và danh sách quyết định còn mở |
| [Product backlog](docs/03-product-backlog.md) | User story, mức ưu tiên, tiêu chí nghiệm thu và điều kiện phát hành |
| [Chuyển PDF một lần](docs/04-chuyen-doi-pdf-mot-lan.md) | Quy trình trích xuất, đối chiếu chính văn và dữ liệu dùng cho ứng dụng |
| [Tên ứng dụng và ASO](docs/05-ten-ung-dung-va-aso.md) | Tên đã chốt, khảo sát sơ bộ và nội dung giới thiệu trên kho ứng dụng |
| [Nền tảng và lộ trình](docs/06-nen-tang-va-lo-trinh.md) | So sánh chi phí Android/iOS, điều kiện thử nghiệm và các bước ra mắt |
| [UX và handoff](docs/07-thiet-ke-ux-va-handoff.md) | Luồng, màn hình, trạng thái, design tokens và component |
| [Mockup và prototype](design/README.md) | File Figma, bản bấm thử và hình tổng quan tám màn hình |
| [Đánh giá UX và độ phủ yêu cầu](docs/08-danh-gia-ux-va-do-phu-requirements.md) | Điểm hợp lý, vấn đề theo ưu tiên và đối chiếu FR-01–17 |
| [Bản sửa sau UX review](docs/09-cap-nhat-thiet-ke-sau-ux-review.md) | Kết quả sửa UX-01–12, 20 nhóm kiểm tra chính + 4 nhóm lỗi lưu; phần Figma đang chờ đồng bộ |
| [Cài đặt, Góp ý và câu kinh](docs/10-cai-dat-gop-y-va-cau-kinh.md) | Prototype v0.3 theo yêu cầu mới; 25 nhóm kiểm tra chính + 4 nhóm lỗi lưu đạt |

Đề xuất MVP: nội dung từ PDF được duyệt, đọc offline, chọn sách–chương–câu, tìm kiếm chữ, tiếp tục đọc, dấu trang và tùy chỉnh hiển thị. Không yêu cầu tài khoản. Tìm kiếm giọng nói, phát nội dung câu và tính năng duy trì thói quen là hướng sau MVP theo nhu cầu đã nêu.

Đã thực hiện: khảo sát chủ dự án, lập yêu cầu, chuyển PDF, thiết kế UX và dựng prototype tương tác. Bản PDF 2.422 trang đã trích thành 4.136.489 ký tự, không dùng OCR. Có [TXT gốc](output/bible/bb.raw.txt), [dữ liệu từng trang](output/bible/bb.pages.jsonl), [manifest](output/bible/bb.manifest.json) và [kiểm tra bản thô](output/bible/bb.raw-qa.json); văn bản chưa được hiệu đính toàn bộ. Chưa thực hiện phỏng vấn/kiểm thử với người dùng cuối hoặc xây bản ứng dụng mobile chạy native.

[Bàn giao chuyển đổi và các phần cần rà soát](output/bible/README.md) có bản đọc theo sách/chương, JSON cấu trúc bản nháp và báo cáo ngoại lệ. Chưa dùng bản nháp tách câu làm chính văn phát hành.
