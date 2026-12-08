# Source D-23 — mã sách, lịch sử3mục, ưu tiên cụm từ

Ngày26/10/2026. **Source đã chỉnh; chưa build APK/Android, chưa chạy instrumentation theo PO.** APK0.1.0-dev và30Android PASS trước đây chưa có thay đổi này. Requirements NL-REQ-1.1/docs1.1.5; nguồn D-23/CHG-010. Không tăng app version.

## Hành vi cuối PO duyệt

- [66mã](../02-requirements/book-abbreviations.csv) đi kèm tên tại Đọc/picker/breadcrumb/kết quả/Đã lưu/sheet câu/footer/Aa preview và lỗi có tên sách, ví dụ Sáng Thế Ký (STK). Mã hoa/thường và1 CO/1CO đều được nhận. Full names và alias cũ giữ; canonical names/IDs/corpus không sửa.
- IME Enter/Search/Done lưu truy vấn xuống máy và ẩn bàn phím. Mở kết quả hoặc chạm lịch sử cũng ghi nhận. Chỉ lưu3mục, mới trước, chống trùng hoa/thường/Unicode/khoảng trắng; không lưu mỗi ký tự hoặc chuỗi rỗng. X chỉ xóa query. Khi ô trống và history rỗng thì ẩn nhãn/gợi ý; có history thì render đúng các mục đã lưu, không có3chip mẫu. Lưu atomic và lỗi có retry. Clear personal data xóa history.
- Giữ AND nguyên từ, dấu/không dấu và literal punctuation như trước. Chỉ đổi thứ tự: cụm liền nhau/đúng thứ tự lên trước, sau đó các câu chứa đủ từ rời; mỗi nhóm giữ sách/chương/câu. Không lọc exact phrase, không bỏ các kết quả rời. Khoảng trắng/linewrap từ PDF tương đương phân cách; text và highlight token không đổi.

## Kiểm chứng thực sự

[58JVM PASS](../../reports/search/20261026-history-ranking/summary.json) chạy offline với `-PcoreOnly=true :core:test`; XML/log giữ riêng trong cùng thư mục, có source hashes. Bao gồm đủ66mã duy nhất/resolve mã có khoảng trắng và label đầy đủ, history cap3/de-dup/rỗng, ranking strict/folded/reversed/linewrap/repeated-token/literal punctuation, cùng test core cũ. Không build Android hoặc tạo APK mới. Kotlin daemon dùng fallback compiler thành công trong môi trường này.

Đã rà source UI, IME handlers, state load/save, optional schema1 field và delete copy. `PersonalStateStoreTest.searchHistoryRoundTripsAtMostThreeAndLegacyStateStillLoads` cùng UI tests đã cập nhật nhưng **NOT_RUN**, không báo persistence/IME/device đã đạt. Danh mục CSV được đối chiếu với thứ tự66code trong BookLabels qua validator docs. Corpus runtime và APK cũ giữ nguyên hash; HTML/Figma gốc không sửa.

## Bàn giao / bước tiếp theo

Chờ PO yêu cầu build. Sau đó compile/lint/instrumentation đúng source và cùng debug signer. Kiểm Enter→X thấy history;4truy vấn chỉ giữ3; đóng/mở app;dedup/chọn lại;nhập nhưng không submit không lưu;chạm kết quả có lưu;X không xóa;Clear personal data có xóa;lỗi write/read/retry không báo lưu giả; schema1 cũ còn bookmarks/position. Kiểm mọi nơi hiển thị mã và labels dài trên màn hẹp/200%font, tìm mã66sách và bảng ranking trên corpus thật. Cài đè bản đã giao phải giữ dữ liệu; lưu evidence bằng runID mới, không ghi đè report cũ. Live email, licensing/proofreading và public release vẫn ngoài phần đã nghiệm thu.

## Cập nhật sau PO yêu cầu build

Các mục chưa build/Android NOT_RUN ở trên mô tả trạng thái trước run mới. [Latest APK](latest-apk.md) nay có build/lint/native evidence cho D-23–D-25 cùng source hashes, ảnh và giới hạn; không ghi ngược các kết quả cũ. Email POST/Inbox và các gate rộng khác vẫn chưa nghiệm thu.
