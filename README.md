# Ngôi lời: Bible Kinh Thánh

**Build hiện hành theo PO:** APK0.1.0-dev/code5 gồm D-23–D-25 đã build/lint và kiểm thử Android. [Artifact/evidence/bàn giao](docs/06-quality/latest-apk.md). Chỉ dẫn chưa build trước đó đã được thay bằng yêu cầu build mới; không gửi mail hoặc publish.

**Hiện hành:** đã build APK **0.1.0-dev/code5** gồm D-20/D-22, có kiểm thử emulator. Xem [APK/evidence và bàn giao](docs/06-quality/latest-apk.md). PO đã cho phép build; lệnh chưa build trước đó được thay thế. Chưa publish Google Play.

**Source D-20 trước đây chờ build; nay đã có APK0.1.0-dev theo PO.** Xem [delta/evidence/handover](docs/06-quality/pending-source-changes.md). Báo cáo Android0.4.0 chỉ áp dụng artifact cũ, không chứng minh renderer/icon hiện tại.

Ứng dụng Android cho người Việt đọc và học Kinh Thánh cá nhân hằng ngày, ưu tiên đọc offline, thao tác đơn giản và chữ dễ đọc. Tên dự án kỹ thuật: **BibleApp**.

**Baseline yêu cầu hiện hành: NL-REQ-1.1 — 26/10/2026.** Nội dung yêu cầu đã được chủ dự án xác nhận final. Bắt đầu tại **[Mục lục SSOT](docs/README.md)** để đọc bộ đặc tả hoàn chỉnh.

## Thứ tự đọc

1. [Sản phẩm](docs/01-product/product-specification.md): mục tiêu, người dùng, MVP, FR/NFR/BR.
2. [Nghiên cứu và quyết định](docs/01-product/research-and-decisions.md): nguồn và lý do chọn phạm vi.
3. [Backlog/AC](docs/02-requirements/backlog.md), [UX/UI](docs/03-ux-ui/ux-specification.md): cần xây gì và hành vi phải đúng thế nào.
4. [Kỹ thuật](docs/04-architecture/technical-specification.md), [nội dung](docs/04-architecture/content-preparation.md), [Android/lộ trình](docs/05-delivery/platform-and-roadmap.md), [kiểm thử](docs/06-quality/verification.md).
5. **[Handover phase hiện tại](docs/00-governance/agent-handover.md)** trước khi tiếp tục lập trình.

## MVP đã chốt

Đọc offline bộ chính văn được duyệt, chọn sách–chương–câu, tìm địa chỉ/từ khóa tiếng Việt, tiếp tục đọc, dấu trang và cỡ chữ/theme. Cài đặt có quản lý dữ liệu, Góp ý và footer một câu ngẫu nhiên kèm địa chỉ. Không có mục Nguồn Kinh Thánh hoặc dòng thẩm định trong hộp câu; metadata và nghĩa vụ quyền nội dung vẫn được quản lý.

Không yêu cầu tài khoản. Voice search, audio, kế hoạch/thói quen, ghi chú/tô sáng, xuất/nhập và chia sẻ nằm sau MVP. Gửi góp ý có thể cần mạng; đọc cốt lõi vẫn offline.

## Hiện trạng

**Đã có ứng dụng Android native Kotlin/Compose và gói dữ liệu toàn bộ PDF cho bản nội bộ.** Module `core` chứa model/tìm kiếm; `app` chứa UI, đọc offline và lưu cá nhân. Bộ 66 sách/1.189 chương thay bốn chương mẫu; [báo cáo Android](docs/06-quality/android-foundation.md) ghi build, APK và kết quả kiểm thử đúng phiên bản. [Prototype HTML 0.3](design/prototype.html) vẫn là artifact thiết kế riêng.

Framework/min OS và lưu trữ/backup đã có [ADR](docs/04-architecture/technical-specification.md). Gói phát hành, hiệu đính/quyền, alias/chỉ mục được nghiệm thu, nơi nhận góp ý và vận hành còn mở. Dữ liệu đầy đủ vẫn chưa phải chính văn phát hành đã duyệt; Figma chưa sync thay đổi cuối. Các giới hạn triển khai không làm thay đổi phạm vi yêu cầu final.

Workspace chưa có Git metadata truy cập được, nên chưa xác minh branch/commit/working-tree. Chưa init/commit/push hoặc phát hành công khai. [Manifest baseline](docs/00-governance/baseline-manifest.json) kiểm tra file, không thay Git history.

## Duy trì và lịch sử

Theo [change control](docs/00-governance/change-control.md): nguồn/lý do → impact → quyết định → docs/IDs → code → evidence → release. Version 2/3 ghi delta thay vì tạo nhiều PRD cạnh tranh.

Chạy `python scripts/docs/validate_baseline.py` để kiểm tra docs; [kết quả](docs/00-governance/validation-report.json) không phải test ứng dụng mới.

[Snapshot lịch sử](docs/history/pre-baseline-1.0/README.md) giữ nguyên byte 88 file trước hợp nhất. Các đường dẫn tài liệu cũ dẫn về nội dung canonical. Mã prototype, assets và corpus được bảo toàn; [audit cũ](docs/audits/2026-10-25/README.md) chỉ là evidence trước chỉ đạo hợp nhất cuối cùng.

Source D-23 mới chưa build theo PO: [tìm kiếm/mã sách/lịch sử](docs/06-quality/search-enhancements.md). APK đã giao chưa chứa delta này.
