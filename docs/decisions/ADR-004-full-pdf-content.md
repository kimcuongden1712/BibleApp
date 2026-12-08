# ADR-004 — Tích hợp toàn bộ dữ liệu PDF vào bản Android nội bộ

Ngày: **26/10/2026**. Trạng thái: **Accepted — quyết định triển khai theo chỉ đạo chủ dự án “Cập nhật dữ liệu bộ kinh thánh đầy đủ không dùng dữ liệu mẫu”**. Baseline yêu cầu giữ `NL-REQ-1.0`; đây là bước thực hiện FR-03/04/06/07/08/17, không bổ sung tính năng sản phẩm.

## Quyết định và nguồn

Thay gói bốn chương mẫu bằng toàn bộ 66 sách/1.189 chương được nhận diện trong `output/bible/bb.structured.json`, sinh từ lớp chữ của PDF 2.422 trang. PDF/raw/structured gốc và assets HTML không bị sửa. Script mới sinh gói runtime, source map và báo cáo riêng tại `output/bible/android-full/`; chỉ tích hợp asset vào `src/debug`.

Quy tắc tách marker được mở rộng có căn cứ nguồn: số trước dấu ngoặc, bốn nhãn câu ghép và hai nhãn có khoảng trắng giữa chữ số. Bảy số trong nội dung/chú dẫn được loại khỏi danh sách marker bằng ngoại lệ có vị trí/giá trị nguồn, giữ nguyên chữ trong văn bản. Mỗi ngoại lệ phải thất bại khi nguồn không còn khớp; không tự sửa từ hoặc điền nhãn thiếu.

Bốn nhãn ghép được biểu diễn bằng một đơn vị có `number` và `endNumber`. Các địa chỉ trong cùng dải mở đúng đơn vị đó và hiển thị dải gốc; không nhân đôi chính văn để giả lập các câu độc lập. Mười lăm nhãn không có trong bản trích được giữ vắng; tìm chúng báo không tìm thấy, không chuyển sang câu khác.

Edition nội bộ `bb-full-81c0c4553133-v1` tách namespace dữ liệu cá nhân khỏi edition sample. Không tự di chuyển dấu trang/vị trí của edition mẫu sang edition mới. File state cũ không bị xóa. `applicationId` debug giữ hậu tố `.sample` để duy trì định danh cài đặt phát triển đã có; tên hiển thị và nội dung không còn gọi là dữ liệu mẫu.

Tìm kiếm dùng bộ văn bản chuẩn hóa trong bộ nhớ và quét ở background; query mới hủy kết quả cũ. Đây chưa phải xác nhận đạt NFR hiệu năng toàn bộ.

## Giới hạn và hệ quả

Gói đánh dấu `full_corpus_unreviewed`, `release_ready:false`. “Đầy đủ” ở đây là toàn bộ sách/chương và phần thân đã trích từ chính PDF, không phải chứng nhận mọi ranh giới câu/chú thích, bản dịch, hiệu đính hoặc quyền phân phối đã được duyệt. Phần nhiều ngôn ngữ và ký hiệu nguồn được giữ nguyên. Tiêu đề giữa câu chưa được tách đầy đủ bằng typography; không dùng quy tắc đoán để xóa dòng khỏi nguồn.

Giới hạn chỉ bốn chương của [ADR-003](ADR-003-debug-content-boundary.md) được thay thế bởi quyết định này. Ranh giới debug/public release, kiểm checksum và điều kiện duyệt/quyền vẫn giữ. Build release tiếp tục bị chặn. Bằng chứng sample trước đó được lưu ở [manifest lịch sử](../../reports/history/android-0.1.0-sample.manifest.json); không chuyển kết quả cũ thành kết quả gói đầy đủ.

Số lượng thực tế, checksum, kiểm thử và APK của bản đầy đủ được ghi tại [báo cáo Android](../06-quality/android-foundation.md), không suy từ ADR. Nghiệm thu chính văn vẫn theo [quy trình nội dung](../04-architecture/content-preparation.md).
