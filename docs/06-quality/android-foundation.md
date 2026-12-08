# Android0.4.0-full — chuẩn bị gửi góp ý qua Gmail

**Báo cáo này là lịch sử0.4.0. Hiện có APK0.1.0-dev theo PO tại [latest APK](latest-apk.md).** Xem [delta/evidence/handover](pending-source-changes.md). Báo cáo Android0.4.0 chỉ áp dụng artifact cũ, không chứng minh renderer/icon hiện tại.

Ngày26/10/2026. Baseline **NL-REQ-1.1**, docs1.1.1; nguồn D-18/CHG-005 và D-19/CHG-006. Đây là APK nội bộ, chưa public release hoặc nghiệm thu toàn MVP.

## Kết quả và artifact hiện hành

| Thuộc tính | Giá trị |
|---|---|
| Version / code | 0.4.0-full /4 |
| Nhãn cài đặt/launcher | Ngôi lời Bible Kinh Thánh |
| Package phát triển | vn.ngoiloibible.app.sample; giữ ID/signing phát triển để cài đè |
| APK cục bộ, bị Git ignore | `artifacts/android/0.4.0/Ngôi lời Bible Kinh Thánh.apk` |
| Kích thước | 20573263 byte |
| SHA-256 APK | `b4e1b26d32223d0360494cca0564ec5ede89c94efbb875a1f72eb573baf6ca62` |
| Content asset SHA-256 | `77a9a7d11614f432df84733a093e22c6dc1b4f6a3bd740dd854c386436c5bb5b` |
| Content revision / edition | 2026-10-26-spacing-1 / bb-full-81c0c4553133-v1 |
| Thiết bị / mạng | emulator-5580, API35, airplane mode trong run |

[Summary](../../reports/android/native-summary.json) ghi **52 JVM +37 Python +27 Android +12 backend mock =128 PASS**; source/APK/content hashes khớp. [Build log](../../reports/android/build.txt) có BUILD SUCCESSFUL; [lint](../../reports/android/lint.xml) có0error/6warning (3dependencyversions,2screenWidth/HeightDp,1applicationicon). [Release guard](../../reports/android/release-guard.txt) thất bại đúng lý do chưa có gói được duyệt/có quyền; không phải release build thành công. UTC của run: `2026-10-26T02:48:16.223497+00:00`.

## Thay đổi đã kiểm chứng

- Application label đúng cả installer/launcher, copy Về Ngôi lời đúng nội dung PO.
- Footer khác khi từ tab khác vào Cài đặt; chạm lại tab hiện tại không đổi. Không cần đóng app. Core kiểm tra loại câu vừa trước và pool một đơn vị.
- Chạm câu thực bằng pointer mở popup địa chỉ/nội dung/Lưu dấu trang, lưu rồi xuất hiện ở Đã lưu; helper và lối Lưu câu cùng hoạt động.
- Picker mở chương hiện tại, chương119 nằm trong vùng thấy/được đánh dấu; đổi sách và query tìm tên sách được giữ.
- Keyword results có nền vàng/chữ đậm, ánh xạ đ/d, dấu/NFC/NFD về nguyên văn; không có clearbutton khi nhập. Saved không tự nhận style tìm kiếm.
- Khải Huyền1:7 hiển thị “Kìa, ngài sẽ cưỡi mây mà đến.”; cả3spacing defects trong câu đã sửa.

27instrumentation cases gồm22case đọc/lưu/UI cũ,3gateway dùng transport giả và2form trạng thái gửi/lỗi. Không gửi tới Google hoặc email thật trong test. [Instrumentation JSON](../../reports/android/instrumentation.json) và [log](../../reports/android/instrumentation.txt) ghi từng case; XML [BibleContent](../../reports/android/core/TEST-vn.ngoiloibible.core.BibleContentTest.xml), [BibleSearch](../../reports/android/core/TEST-vn.ngoiloibible.core.BibleSearchTest.xml), [SearchHighlight](../../reports/android/core/TEST-vn.ngoiloibible.core.SearchHighlightTest.xml) ghi52JVM. [Python log](../../reports/android/fixture-tests.txt) có12test công cụ sample cũ và25test gói full/overlay.

Ảnh native đúng APK: [Đọc](../../reports/android/screens/reader.png), [popup lưu câu](../../reports/android/screens/verse-popup.png), [picker chương119](../../reports/android/screens/current-chapter-picker.png), [highlight](../../reports/android/screens/search-highlight.png), [Về Ngôi lời](../../reports/android/screens/about.png), [footer](../../reports/android/screens/settings.png). Ảnh popup/picker/About chụp nội dung sheet, không nhầm activity phía sau.

## Nội dung và giới hạn

Gói có66sách/1189chương/31082đơn vị/31086nhãn,4dải ghép và15nhãn vắng theo nguồn; không điền từ bản khác. [QA](../../output/bible/android-full/bible_content.qa.json) kiểm tái dựng nguyên bản trước overlay; [source map](../../output/bible/android-full/source-map.json) giữ originalText/offsets. [ADR-005](../decisions/ADR-005-editorial-spacing-overlay.md) ghi555sửa spacing ở447đơn vị, nguyên bản không bị sửa. [Audit](../../output/bible/android-full/bible_content.spacing-audit.json) còn1291ứng viên chưa review; không tuyên bố toàn corpus hết lỗi. Headings/chú dẫn giữa câu chưa tách hết, còn gap FR-04/BR-04/FR-08.

TalkBack, systemfont200%, NFR p95/1000bookmarks, thiết bị thật/OSmatrix, processdeath/upgrade/retryUI toàn bộ và UAT chưa hoàn tất. 15nhóm TEST-A vẫn NOT_RUN ở cấp nghiệm thu đầy đủ. [Góp ý](../../backend/feedback-apps-script/README.md) có Android transport/API code, mailbox anhtt.coder@gmail.com đã chốt; Google OAuth/deployment URL/live email còn thiếu, FR-18 chưa nghiệm thu. Quyền INTERNET được thêm chỉ phục vụ gửi do người dùng bấm; đọc cốt lõi vẫn offline, không có secret trong APK.

## Lịch sử giữ nguyên

- [Sample0.1](../../reports/history/android-0.1.0-sample.manifest.json):46PASS,4chương113câu.
- [Full0.2](../../reports/history/android-0.2.0-full.manifest.json):75PASS trước delta UI/spacing; không dùng thay128test hiện hành.
- [Full0.2run1 lỗi](../../reports/history/android-0.2.0-full-run1-failed.manifest.json): shared persisted UI state; cô lập trước Activity rồi chạy lại.
- [0.3run1](../../reports/history/android-0.3.0-run1-failed.manifest.json):21PASS/1FAIL vì assertion so cả label TextField, trong khi EditableText đã đúng. Sửa kiểm exact EditableText, tag capture modal, rebuild rồi22PASS. Không đổi query behavior chỉ để làm test xanh.
- [Baseline1.0.1](../history/NL-REQ-1.0-docs-1.0.1/manifest.json) giữ104file docs/source/data/evidence trước thay đổi. HTML/Figma gốc không sửa.

## Tái lập

Python3.10+, JDK tương thích Gradle9.1/AGP9.0 (máy thực đã dùngJDK25), Android SDK36/build-tools36.0.0/platformtools. Wrapper pin SHA, dependencies pin/lock; cấu hình SDK qua local.properties/ANDROID_HOME. Cache/SDK ở .tooling bị ignore. Lần đầu cần mạng, --offline chỉ khi cache đủ.

```powershell
python scripts/android/prepare_full_content.py
python scripts/android/prepare_full_content.py --output-dir app/src/debug/assets
.\gradlew.bat --gradle-user-home .tooling/gradle-home :core:test :app:assembleDebug :app:lintDebug :app:assembleDebugAndroidTest --no-daemon --console=plain *> reports/android/build.txt
python scripts/android/run_device_tests.py --adb .tooling/android-sdk/platform-tools/adb.exe --serial emulator-5580
.\gradlew.bat --gradle-user-home .tooling/gradle-home :app:preReleaseBuild --no-daemon --console=plain *> reports/android/release-guard.txt
```

Guard phải exit khác0 đúng lý do; sau kiểm riêng mới chạy collector. Trước run mới lưu evidence current theo change control. Dùng emulator riêng, runner chỉ clear package phát triển trên serial chỉ định, không thiết bị cá nhân. Trên máy khác dùng đường dẫn ADB/emulator thực tế; trên Unix dùng ./gradlew.

```powershell
python scripts/android/collect_evidence.py
python scripts/docs/validate_baseline.py
```

Core có thể chạy không SDK bằng -PcoreOnly=true. Collector chạy Python suites và kiểm report đã có, không tự build/chạy device hoặc chứng nhận mọi AC. Không chạy sample packager để thay gói full. Handover tại [đây](../00-governance/agent-handover.md).

## Phase email0.4 — kết quả và bước phụ thuộc

[Backend report](../../reports/feedback/backend-tests.json) có12PASS dùng Google services giả lập, không gửi thư. Core có5test mới validation/retry UUID, Android có3test payload/receipt/endpoint và2test form lỗi/busy. Tổng128PASS; [archive0.3](../../reports/history/android-0.3.0-full.manifest.json) giữ106PASS của bản trước. Không cộng kết quả run cũ vào run mới.

Mặc định BuildConfig.FEEDBACK_ENDPOINT trống nên APK báo đang chờ kích hoạt khi gửi, không giả xác nhận. Hướng dẫn [kích hoạt Google một lần](../../backend/feedback-apps-script/README.md): owner cấp send-mail scope và DeployWebApp, cung cấpURLexec, build -PfeedbackEndpoint=URLthật rồi đối chiếu receipt với mailbox. Chưa có bằng chứng endpointlive, mailInbox hoặc policyretentionhộpthư đã duyệt. SDK/corpus/27testsairplane không thay kiểm chứng gửi thật. ADR-006 ghi giới hạnquota20/ngày và chống trùng24h.
