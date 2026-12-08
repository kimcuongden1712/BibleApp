# Hồ sơ delta D-20–D-22 — 26/10/2026

**29/10/2026 D-27:** source contact-only đã thay build cũ; xem [hồ sơ/evidence hiện hành](../releases/1.0.0/README.md). Những delta/build bên dưới là lịch sử; không coi APK D-25 đã chứaD-27.


Lịch sử trước khi PO yêu cầu build: **Implemented in source; Android build, lint và device tests NOT_RUN theo yêu cầu PO chưa build APK mới.** Không có APK mới cho thay đổi này. Bản0.4.0-full và128PASS trong native-summary.json là bằng chứng của source đã lưu tại snapshot1.1.1; không dùng để kết luận source hiện tại đã chạy trên máy.

## Phạm vi và kết quả

- CHG-007/D-20: tiêu đề/tóm tắt/ghi chú mục đậm; tăng số câu1sp và đậm; dropdown mở tìm sách “Chọn đoạn”; icon Bible. AC-01.3/01.6/02.5/07.1 giữ IDs; AC-02.5 mới thay entry lưới chương của D-18.
- Đã đối chiếu font và text toàn2422trang PDF.2618section,1715dòng tiêu đề tách khỏi text câu,6anchor giữa câu dùng UTF-16. Dân số ký1 có summary và Kiểm tra dân số trước câu1, Bộ tộc Lê-vi trước câu47. Gói66sách/1189chương/31082đơn vị/31086nhãn,4dải ghép/15nhãn vắng giữ nguyên.555spacingoverlay có nguồn được giữ;1291ứng viên spacing khác chưa hiệu đính.
- [ADR-007](../decisions/ADR-007-source-font-heading-separation.md) giải thích phân loại/reconstruction; [source-map](../../output/bible/android-full/source-map.json) lưu source spans và originalText; [typography](../../output/bible/pdf-typography.json) là bằng chứng font, không phải bản duyệt nội dung.
- [Icon outline](../../design/app-icon/icon.svg), [preview](../../design/app-icon/preview.png) đã được xem bằng ảnh; chữ Bible, nền xanh rừng/giấy. Adaptive icon đã gắn manifest nhưng chưa thử launcher/cài đè trên máy.
- URL góp ý được cấu hình công khai tại app/feedback.properties (thay đổi trước D-20). GET health trả thiếu doGet; chưa gửi mail thật. Cần sửa deployment theo backend README, không đổi form đã duyệt.

## Kiểm chứng thực sự đã chạy

[Hồ sơ máy đọc](pending-source-changes.json) chứa hash source và evidence. Chạy Python unittest28case: PASS, gồm tái dựng raw toàn bộ, mọi dòng bold trong chapter body có section source, các tiêu đề Dân số ký1,6offset giữa câu và bảo toàn ranges/gaps. Log tại [headings-tests](../../reports/feedback/headings-tests.txt).

Chạy `gradle -PcoreOnly=true :core:test` offline:54JVM cases PASS, gồm chấp nhận nhiều section offset và từ chối offset vượt text. Đây chỉ là JVM, không build ứng dụng Android. Kotlin daemon không kết nối được trong sandbox nên compiler dùng fallback thành công; log tại [headings-core-tests](../../reports/feedback/headings-core-tests.txt). XML kết quả run này được sao lưu riêng dưới reports/feedback/headings-core để không nhầm với evidence Android0.4.0.

XML resource/manifest được parse và đối chiếu tham chiếu icon. Chưa chạy AAPT, Android compilation/lint, UI instrumentation, system font-scale hoặc kiểm tra cài đặt/launcher mới; static XML không thay được các bước đó. HTML/Figma cũ giữ nguyên, không tuyên bố đã sync.

## Handover / bước tiếp theo

1. Đọc docs/README.md → handover → backlog/UX → hồ sơ này. Không khôi phục entry Chương từ test/report0.4.0 cũ.
2. Quyết định lịch sử đã được thay thế: PO nay yêu cầu build; xem latest-apk.md. Không tự thay APK cũ hoặc gửi email thử.
3. Khi được phép build: chạy JVM/Python, Android debug compile/lint/instrumentation đúng source; kiểm tra Dân số ký1 (câu1/47), Genesis2:4 có tiêu đề giữa câu, chương dài/đọc tiếp, search không trả tiêu đề, bookmark không lẫn tiêu đề, số câu12spBold với system scale, picker sách→chương→câu và giữ tìm kiếm.
4. Cài/cài đè trên emulator hoặc máy được chỉ định, kiểm tra launcher thường/tròn chữ Bible và nhãn app, state cũ không mất. Gắn APK SHA/version/environment vào evidence và registry. Chỉ sau đó đóng pending record; không refresh hash để giả đạt kiểm thử.
5. Phát hành công khai vẫn bị chặn vì corpus unreviewed/license và các gate MVP còn mở. Không init/push/publish. Workspace chưa có Git metadata truy cập được.

Original88files, snapshot136files của revision1.1.1 và snapshot47files nguồn trước headings được giữ. Không có thay đổi Figma/HTML, dependency hoặc dịch vụ ngoài.

## D-21 / CHG-008 — cấu hình version mới chưa build

Source Gradle nay dùng debug0.1.0-dev/code5 cố định, overrides cho store đã ghi trong [version policy](../05-delivery/versioning-policy.md). Chỉ rà cấu hình và source diff, chưa chạy Gradle/Android.28Python/54JVM ở trên kiểm code/data không đổi trong D-21; không dùng chúng để tuyên bố Gradle overrides đã được compile. Kết quả Android0.4.0 và snapshots vẫn giữ nguyên.

## Hiện hành: đã build và kiểm tra

[Latest APK](latest-apk.md) ghi run được PO cho phép, cả source/build/emulator/Python/lint và hạn chế. Các mục NOT_RUN trước đó là lịch sử trước build; pending JSON nay có status verified_internal_debug_build và hash report mới. native-summary0.4.0 vẫn là evidence lịch sử; không ghi đè registry cũ.
