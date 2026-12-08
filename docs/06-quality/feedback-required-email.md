# D-24 — email bắt buộc, lỗi gửi và hướng dẫn đọc

Ngày26/10/2026, CHG-011. **Source đã sửa, chưa build APK/Android hoặc chạy instrumentation.** Cộng dồn D-23 chưa có trong APK đã giao; version vẫn0.1.0-dev/code5. Không deploy ngoài hoặc gửi email thử.

## Góp ý

Email nay bắt buộc ở UI/core/Apps Script: bỏ trống báo Vui lòng nhập email., sai định dạng báo tại trường và không gọi submit. Draft giữ khi lỗi; retry giữ request ID/payload như trước. Email là Reply-To, To cố định anhtt.coder@gmail.com. Gateway không parse HTML thành kết quả thành công; báo Kênh góp ý hiện chưa sẵn sàng. Nội dung vẫn được giữ; vui lòng thử lại sau. Có copy riêng cho DISABLED/BUSY.

GET kiểm trạng thái không POST/gửi thư: sandbox ban đầu URLError, lần có mạng trả HTTP200 nhưng nonJSON, thiếu doGet trong deployment hiện tại. [Report](../../reports/feedback/20261026-required-email/endpoint-health-network.json) có method/email_sent=false và classification, không ghi payload/email người dùng. Không suy từ GET rằng đã kiểm POST hoặc biết mọi nguyên nhân của lỗi POST người dùng gặp; tuy nhiên health hiện không đúng code/contract của repo.

**Bước bên ngoài còn thiếu:** chủ tài khoản cập nhật đúng version deployment từ [Code.gs](../../backend/feedback-apps-script/Code.gs) theo [hướng dẫn recovery](../../backend/feedback-apps-script/README.md), chạy authorizeMailService/cấp quyền nếu cần và FEEDBACK_ENABLED=true. Agent không có editor session/quyền tài khoản. Chỉ sửa repo hoặc app sẽ không cập nhật /exec. Giữ URL deployment cũ khi update; nếu đổi URL cần đổi config ở build được PO cho phép. Gửi thật/mailbox vẫn NOT_RUN, không coi mock/HTTP200 là đã sửa delivery end-to-end.

## Helper màn Đọc

Nguồn prototype ngoài repo ngoi-loi-prototype.html đã được đọc; [evidence](../../reports/feedback/20261026-required-email/prototype-hint-evidence.json) giữ filename/hash/CSS và hành vi lưu. Copy trong prototype và Android trước sửa trùng nhau: Chạm vào câu để lưu dấu trang, hoặc chọn “Lưu câu”. Sai khác nằm ở bố cục/hành vi: prototype có nền mềm bo góc, icon bookmark, X để ẩn và nhớ lựa chọn, tự ẩn sau bookmark thành công.

Source Android đã thêm đúng phần trên, copy13sp/19.5sp, X48dp/nhãn Ẩn hướng dẫn lưu câu. readingHintDismissed là optional boolean schema1, mặc địnhfalse cho file cũ, load/save bằng AtomicFile. Chỉ publish ẩn sau commit thành công, bookmark transaction cùng lần ghi; giữ hint item trong LazyColumn để không đổi offset hai header của reading anchor. HTML/Figma/external prototype gốc không bị sửa.

## Kiểm chứng và bàn giao

[Summary](../../reports/feedback/20261026-required-email/summary.json) có **59JVM PASS** và **13backend mock PASS**, source hashes/log/XML riêng. Core thêm missing-email validation, backend mock kiểm chặn rỗng/sai/email header injection và Reply-To, không MailApp thật. Đã đọc source UI/gateway/optional schema/hint anchors; chưa compile Android. UI/gateway/store/hint tests đã thêm hoặc sửa nhưng NOT_RUN. Không dùng30PASS của APK cũ chứng minh helper/email mới.

Khi PO yêu cầu build tiếp: chạy native validation email bắt buộc/draft retry/HTMLerror; hint hiển thị/X/persist/cold start/legacy state/commit failure/bookmark hide/reading anchor; đồng thời IME/history/ranking/66labels D-23. Giữ same signer/version và runID mới, không ghi đè evidence cũ. Hoàn tất deployment/GET health rồi mới thử POST khi user cho phép gửi thư và đối chiếu receipt trong mailbox. Nội dung/quyền/public-release gates vẫn mở.

## Cập nhật sau PO yêu cầu build

Các mục chưa build/Android NOT_RUN ở trên mô tả trạng thái trước run mới. [Latest APK](latest-apk.md) nay có build/lint/native evidence cho D-23–D-25 cùng source hashes, ảnh và giới hạn; không ghi ngược các kết quả cũ. Email POST/Inbox và các gate rộng khác vẫn chưa nghiệm thu.
