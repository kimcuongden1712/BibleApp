# Build nội bộ hiện hành — contact-only / 0.1.0-dev

**Build mớiD-28:** [JSON/manifest release và evidence](release-content-packaging.md). DebugAPK mới36cases, core65cases; [APKdebug](<../../artifacts/android/0.1.0-dev/20261029-release-assets-01/Ngôi lời Bible Kinh Thánh.apk>). UnsignedAABvàsmokerelease ở reportD-28, khôngupload. Bản contact-only bên dưới là lịch sử trướcD-28.

## Lịch sử D-27

Ngày29/10/2026; run20261029-contact-only-01, D-27/CHG-013. [Build report](../../reports/builds/20261029-contact-only-01/build.json), [36cases Android](../../reports/builds/20261029-contact-only-01/instrumentation.json), [hồ sơ policy/listing/release](../releases/1.0.0/README.md).

- Debug0.1.0-dev/code5, packagevn.ngoiloibible.app.sample; cùng debug signer cũ. [APK kiểm thử](../../artifacts/android/0.1.0-dev/20261029-contact-only-01/Ngôi lời Bible Kinh Thánh.apk).
- SHA256afab08f1b568115efea47248a0f190cf6921b0e1c59d8cdcb4e880e6ad63f324.
- Build debug/testAPK PASS; lint0error/6warnings; 36nativePASS trên emulator5580/API35/airplane. Core59cachedPASS không phải chạy lại độc lập.
- Góp ý chỉ exactcopy PO và đóng, không input/send/draft/mailto. INTERNET vắng trong mergedAPK; Gateway cũ không có trong mainDEX, chỉ giữ ởandroidTest để thử mock lịch sử. Không gửi mail thật.
- Corpus/checksum/edition giữ nguyên; source nội bộ chưa duyệt/quyền chưa xác minh. Releaseguard được kiểm và vẫn chặn; không cóAAB/upload/publish.

Build D-25 trước đó giữ nguyên tại [run02 cũ](../../reports/builds/20261026-search-feedback-light-02/build.json), nguồn và docs cũ trong snapshotdocs1.1.8. Không ghi đè hoặc dùng kết quảform cũ chứng minhcontact-only. Mỗi artifact phân biệt bằngrun/hash, không tăngversiontheotask. Chưa nghiệm thuAPI26/36/16KB/realdevice/font200%/TalkBack/toànMVP; các giới hạn trongreport vẫn áp dụng.
