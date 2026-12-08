# ADR-010 — Đóng gói JSON và kiểm tra manifest cho release

Ngày29/10/2026; D-28/CHG-014. Accepted trong phạm vi yêu cầu đưa JSON vào nguồn tài nguyên release và đồng bộ loader. Thay giới hạn kỹ thuật debug-only của ADR-003/004, không thay nguồn PDF hoặc tạo bằng chứng quyền/duyệt nội dung.

## Quyết định

- Dữ liệu chuẩn tiếp tục ở output/bible/android-full; debug assets không đổi. Script prepare_release_content.py sao chép nguyên byte chính văn vào app/src/release/assets/bible_content.json và sinh manifest release riêng.
- Manifest release có purpose=release_candidate_full_corpus, packaging_variant=release, hash manifest nguồn và distribution_approval=unverified_not_authorized_for_public_distribution. content_status=full_corpus_unreviewed và release_ready=false giữ nguyên ý nghĩa; không gắnVIE1934/PublicDomain hoặc tự chốt proofreading.
- ContentPackageContract trong core kiểm schema, purpose theo BuildConfig.BUILD_TYPE, hashJSON/PDF, asset name, status và edition. Debug/release dùng cùng content edition, không tự đổi đường dẫn dữ liệu cá nhân. Bản metadata bị tráo giữa hai variant hoặc checksum sai bị từ chối; counts/66books/1189chapters/ranges tiếp tục được loader kiểm.
- preReleaseBuild phụ thuộc verifyReleaseContent: chỉ cho local build khi gói release khớp canonical/source manifest. Bỏ lỗi chặn vô điều kiện; quy trình publication approval/upload signing nằm riêng trong readiness. Không dùng một cờGradle để biến license thành approved.
- Release signing chưa cấu hình; có thể tạo unsignedAAB/APK để kiểm đóng gói/R8. Không upload hoặc phát hành; localAAB không có nghĩa đủ điều kiệnPlay.

## Đồng bộ và kiểm chứng

Sau khi canonicalJSON thay đổi: chạy python scripts/android/prepare_release_content.py; không sửa riêng releaseJSON. Hash/chính văn/edition và nhãn câu ghép/vắng phải giữ đúng nguồn. Không chạy sample packager.

Core tests kiểm purpose/hash/schema/status/edition; Python tests kiểm staging determinism/corruption/source preservation. Build debug/release và kiểmZIPAAB/APK xác minh assets. Runtime report phải tách debug/release và signer thử nghiệm nếu có. [Evidence/handover](../06-quality/release-content-packaging.md).
