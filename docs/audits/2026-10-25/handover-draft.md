# Bàn giao tạm cho coding agent — chưa phải baseline lập trình

Ngày: 25/10/2026. Trạng thái: **Draft / Stage 1–2**. Chỉ sử dụng để tiếp tục audit và chuẩn bị hợp nhất tài liệu sau khi được chủ dự án cho phép.

## Dự án và trạng thái

Tên đã được chủ dự án xác nhận: **Ngôi lời: Bible Kinh Thánh**. Người dùng ưu tiên: người Việt đọc/học cá nhân; mục tiêu bản đầu đơn giản, đọc hằng ngày kể cả khi không có mạng. PDF được chuyển text một lần trong quy trình nội bộ. Android là ngữ cảnh hiện tại; framework, database, minimum OS và lịch phát hành chưa được quyết định.

**Chưa có approved consolidated baseline hoặc Git commit xác minh được.** Workspace được audit là `D:\2.Git\BibleApp`, nhưng Git báo không phải repository. Không tự init, tạo nhánh hay push; hỏi chủ dự án sau khi trình báo cáo.

## Đọc theo thứ tự

1. [Điểm vào hồ sơ audit](README.md), [báo cáo](audit-report.md), [đề xuất quản trị](proposed-structure-and-governance.md).
2. [PRD hiện có](../../01-yeu-cau-san-pham.md), [research/decision log](../../02-khao-sat-va-quyet-dinh.md), [backlog](../../03-product-backlog.md). Các chi tiết đề xuất chưa mặc nhiên approved.
3. [UX handoff](../../07-thiet-ke-ux-va-handoff.md), [đánh giá cũ](../../08-danh-gia-ux-va-do-phu-requirements.md), [bản sửa v0.2](../../09-cap-nhat-thiet-ke-sau-ux-review.md), [thay đổi v0.3](../../10-cai-dat-gop-y-va-cau-kinh.md).
4. [Asset guide](../../../design/README.md), [pipeline dữ liệu](../../04-chuyen-doi-pdf-mot-lan.md), [bàn giao dữ liệu](../../../output/bible/README.md), [ma trận audit](traceability-gaps.csv).

Đây là thứ tự đọc các nguồn **đang tồn tại**, không khẳng định các nguồn này đã được hợp nhất. Index canonical `docs/README.md` và governance chính thức còn là đề xuất.

## Mã và dữ liệu đã có

- `design/prototype-fragment.html`, `prototype-app.js`, `prototype-shell.html` và `prototype-data.js/.json`: source prototype HTML/CSS/JS, revision 0.3.0; 4 chương/113 câu mẫu chưa hiệu đính.
- `design/prototype.html`: generated standalone; in-memory assembly khớp nguồn. Không sửa riêng generated HTML để tạo một bản cạnh tranh.
- `prototype-app.js`: một client-side IIFE, state, localStorage, đọc/tìm/lưu/hiển thị, draft góp ý trong bộ nhớ và adapter host tùy chọn. Chưa có API gửi góp ý.
- `scripts/`: extraction/structure, build, browser tests, exporters và historical Figma scripts. Nhiều đường dẫn runtime/font/browser cố định theo máy; chưa có dependency manifest/lock/CI portable.
- `output/bible/`: 2.422 trang raw, draft 66 sách/1.189 chương; 40 chương có issue số ứng viên. Chưa có corpus release-ready hoặc phê duyệt edition/license/reviewer.
- Không tìm thấy Android source, Gradle, manifest, APK/AAB hay build/release configuration. Không lựa chọn Kotlin/Flutter/Room/SQLite bằng suy đoán.

## Thiết kế và bằng chứng

HTML v0.3 có bỏ nguồn trong Cài đặt, thêm Góp ý, footer một câu ngẫu nhiên với địa chỉ và bỏ dòng trạng thái trong hộp chọn câu. Những thay đổi tổng quát có yêu cầu PO; validation form/cadence/draft là designer choices cần review trước release.

Giữ nguyên file Figma gốc, token, source, screenshots và execution ledgers. Figma còn issue ô số và chưa sync v0.2/v0.3; không replay generated scripts hoặc tạo lại file để che sự khác revision. Các blocker quota/Guest là trạng thái được ghi trước đó, chưa được kiểm tra lại trong audit.

Hai báo cáo hiện có ghi **25 nhóm chính + 4 nhóm lỗi lưu đạt**, cùng hash HTML `c8a2240f70c77e93929faa6b3452b10f8e79e6c796a71030a91dc513a985299c`. Audit kiểm tra hash/case và assembly, **không chạy lại tests**. Không chuyển kết quả browser thành chứng nhận offline Android, TalkBack, font hệ thống 200%, hiệu năng, lifecycle/nâng cấp hoặc recovery.

## Công việc hiện tại và hành động tiếp theo được phép

Nhiệm vụ hiện tại là **tài liệu/audit**, không triển khai feature. Đọc báo cáo và các cổng G1–G5. Chờ chủ dự án xem audit và cho phép hợp nhất; sau đó mới thực hiện quy trình đề xuất, vẫn phải xin phê duyệt baseline cuối riêng.

Trước cổng duyệt chỉ tiếp tục kiểm tra/đính chính hồ sơ audit dựa trên file thực. Không sửa tài liệu gốc, source app, dependency, data hay design assets. Không publish/commit/push/đổi quyền dịch vụ. Không lưu credential vào docs.

Các quyết định mở quan trọng: Git checkout; attribution sau khi bỏ entry nguồn; góp ý thuộc release nào/delivery/retention/owner; cadence footer và chi tiết form; nguồn thiết kế hiện hành giữa HTML/Figma; nội dung/quyền/người duyệt; framework/OS/backup/thị trường/ngân sách/ngày phát hành.

## Cách xác minh một tuyên bố

1. Kiểm tra lại cwd, cấu trúc file, Git branch/status nếu có; đừng coi kết quả lần trước là hiện tại.
2. Đọc định nghĩa ID và source/approval của item; không tự renumber FR-01 thành FR-001 hoặc suy approval từ việc prototype đã có code.
3. Khi nói implemented: dẫn path/symbol, dữ liệu/build và phạm vi. Khi nói tested: dẫn case, report, môi trường, timestamp và checksum phù hợp. Nếu thiếu ghi `UNVERIFIED/MISSING`, không hoàn thiện từ trí nhớ.
4. Chạy `python docs/audits/2026-10-25/validate_audit.py` để so file hiện tại với snapshot và kiểm tra hồ sơ. Không chạy lại capture để xóa dấu vết thay đổi. Các test ứng dụng hiện phụ thuộc môi trường máy; chỉ chạy khi nhiệm vụ sau cho phép và giữ evidence cũ trước.
5. Mọi thay đổi sản phẩm đi qua impact analysis và PO decision. Approval tổ chức tài liệu, approval requirement, approval baseline và approval release là các bước khác nhau.

Hồ sơ này cung cấp facts và link cục bộ để agent mới không cần chat hoặc phiên Figma. Nó không thay thế quyết định còn mở hay cấp phép bắt đầu lập trình chính thức.
