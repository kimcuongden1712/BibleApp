# Release content packaging — D-28 / CHG-014

Ngày29/10/2026. Baseline NL-REQ-1.1; docs1.1.10. Nguồn: PO yêu cầu đưaJSON vào tài nguyên release và đồng bộ manifest/loader. [ADR-010](../decisions/ADR-010-release-content-packaging.md).

## Hành vi sau thay đổi

Debug dùng app/src/debug/assets; release dùng app/src/release/assets. Cả hai đọc JSON bên trong bộ cài, không đọc file ngoài thiết bị/không cầnserver/mạng/PDF khi chạy. Chính văn và edition giữ nguyên. Release có manifest purpose riêng, checksum và metadata unverified rõ ràng; release_ready=false không còn bị hiểu nhầm là “không được build local”. Đây vẫn là trạng thái chưa được duyệt công khai.

Script staging sinh release assets từ canonical output, không phải một bản chính văn sửa riêng. verifyReleaseContent đối chiếu bytes/hash/nguồn trước build. Loader kiểm ContentPackageContract theo variant và tiếp tục kiểm counts/ranges. Scope không bao gồm chốt nguồnVIE1934, rights, signingupload hoặc publish.

## Evidence

[Build/runtime và artifact report](../../reports/builds/20261029-release-assets-01/build.json). Kết quả thực tế và giới hạn đọc tại report; không lấy kết quảdebug làm release runtime hoặc tuyên bố đủ quyền. Snapshotdocs1.1.9 trước sửa giữ300files, gồm sourceD-27; [manifest](../history/NL-REQ-1.1-docs-1.1.9/manifest.json).

## Build lại

1. python scripts/android/prepare_release_content.py
2. gradlew :core:test :app:bundleRelease :app:assembleRelease :app:lintRelease (SDK/JDK theo ADR-001; versionname/codetheoversionpolicy).
3. Kiểm bundle/APK chứa đúngjson/manifest, hash và metadata; giữreport/artifact theo run mới.

Nếu gói canonical đổi nhưng quên chạy bước1, verifyReleaseContent phải chặn. Không tự cập nhật hash để che sửa chính văn. Khóa ký upload/chính sách nội dung/privacyURL/Console acceptance vẫn kiểm riêng theo [release readiness](../releases/1.0.0/README.md).

## Kết quả run20261029-release-assets-01

Build debug/testAPK, unsignedbundleRelease/assembleRelease và lintRelease thành công. Core65PASS (6case contract mới); Python staging3PASS; debug36nativePASS trên API35emulator5580/airplane. LintRelease0error/6warnings. Lockfiles được bổ sung release configurations nhưng không đổi coordinate/version dependency nào so với snapshot1.1.9.

ZIPAAB/APK chứa nguyên byte chính văn, checksum37940adf7a7c1d7b951faec99047e65798bcafcd254fcb3951f08cb0bb7e7cbb; manifestpurpose release_candidate_full_corpus và edition bb-full-81c0c4553133-v1. APKrelease khôngdebuggable/INTERNET/PreviewActivity; zipalign16KBPASS. Không thay nhãn vắng/dải ghép/chính văn.

UnsignedAAB khoảng5.44MB, version0.1.0/code5 theo default; không phải1.0.0/codestoređãchốt. [AABlocalchưaký](<../../artifacts/android/release-candidate/20261029-release-assets-01/Ngôi lời-release-unsigned.aab>). SHA2564f5dfcb3d5765391fb844359f1f20e5097a7b86d4173850cb3f2853da3c0a750.

Runtime release smoke: một build phụ dùng initGradle test-only để kýdebug, cài mới packagevn.ngoiloibible.app trên emulator task riêng, vẫn release/nondebuggable/R8. Đã mở reader và thấy câu đầu offline, [report](../../reports/builds/20261029-release-assets-01/release-runtime.json), [ảnh](../../reports/builds/20261029-release-assets-01/release-reader.png). Init/log/probeAPKđược giữ trongreport; không được upload probeAPK dùng testkey. UnsignedAABgốc được lưu trước bước này; không dùng chữ kýdebug thayuploadkey.

Đây là smoke release, không nghiệm thu toàn bộ release hoặc APKsplit sinh từPlay. Chưa kiểm API26/36,thiết bịthật,16KBruntime/toànNFR/quyền/pháthành. Edition giữ nguyên tránh tự chuyển file dữ liệu cá nhân; không tuyên bố đã kiểm mọi migration/upgrade. Không gửi mail, thayAppsScript, tạouploadkey hoặc publish.
