# Hướng dẫn BibleApp

- Tên sản phẩm: **Ngôi lời: Bible Kinh Thánh**; baseline `NL-REQ-1.1`. Đọc `docs/README.md`, rồi `docs/00-governance/agent-handover.md`.
- FR/NFR/BR chỉ định nghĩa trong product spec; US/AC trong backlog. Giữ IDs, không suy scope từ trí nhớ/task lịch sử.
- Theo change control khi đổi yêu cầu/code: nguồn, tác động, quyết định, docs, implementation, evidence và release.
- Tách HTML, Figma và Android. Có project Kotlin/Compose `:core`/`:app`; đọc evidence Android hiện hành, không báo native done từ report browser.
- Stack/min SDK/AtomicFile đã ghi ADR-001/002; dữ liệu đầy đủ nội bộ theo ADR-004. Feedback service, gói release/quyền và nghiệm thu MVP còn mở; ghi ADR cho lựa chọn mới.
- Không sửa `docs/history/pre-baseline-1.0/files/`; không dùng audit cũ làm gate hiện hành.
- Không lưu credential hoặc mật khẩu PDF vào repo/docs/log. Corpus draft không phải chính văn đã duyệt/có giấy phép.
- Android dùng toàn bộ 66 sách/1.189 chương từ PDF trong debug assets; giữ dải câu ghép và 15 nhãn vắng theo nguồn, không tự điền từ bản dịch khác. Không chạy lại script sample để thay gói đầy đủ.
- Chạy `python scripts/docs/validate_baseline.py` khi đổi docs; test app riêng cần case/build/data/environment và evidence.
- Kiểm tra Git branch/status thực tế; không tự init/push/publish/release nếu task chưa cho phép.
