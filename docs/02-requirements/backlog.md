# Backlog và tiêu chí nghiệm thu

Baseline: **NL-REQ-1.1 — 26/10/2026**. Phạm vi yêu cầu đã được chủ sản phẩm chốt. Nguồn định nghĩa FR/NFR/BR là [đặc tả sản phẩm](../01-product/product-specification.md); tài liệu này là nguồn chuẩn cho story, ưu tiên, phụ thuộc và acceptance criteria (AC). Các ID US-00–11 và 48 AC cũ được giữ; US-12–13 và 10 AC Góp ý/footer, thêm5AC theo D-18; tổng cộng **14 story và 63 AC**.

**Chốt yêu cầu không phải hoàn thành story.** Android `0.3.0-full` có toàn bộ66sách/1189chương/31082đơn vị,4dải ghép và15nhãn vắng từ PDF. [Báo cáo Android](../06-quality/android-foundation.md) có106PASS (47JVM+37Python+22instrumentation API35/airplane), lint0error/6warning. D-18 sửa UI/spacing theo phản hồi PO; còn hiệu đính/quyền, gửi góp ý thật và AC/NFR toàn bộ chưa đạt. Registry giữ trạng thái từng phần, không đóng story bằng tổng PASS.

“Đầy đủ” mô tả phạm vi sách/chương và phần thân trích từ nguồn, không chứng nhận mọi ranh giới câu hoặc chú thích. Tiêu đề giữa câu/chương và chú dẫn chưa tách hoàn toàn khỏi văn bản câu nên còn có thể lọt vào tìm kiếm; FR-04/FR-08 và BR-04 chưa được đóng. Không bù 15 nhãn thiếu từ ấn bản khác hoặc tách văn bản nhãn gộp thành những câu suy đoán.

## 1. Danh sách triển khai và trạng thái

Mục tiêu phát hành của các Must là **MVP 1.0 — dự kiến, chưa phát hành**. Đây là nhãn kế hoạch, không phải release ID hoặc ngày cam kết. Should giữ sau MVP; chỉ vào một release khi có quyết định thay đổi. Thứ tự sau thể hiện giá trị/phụ thuộc, không ép thành các sprint tuần tự.

| Ưu tiên | Story và giá trị | FR | Phụ thuộc | Trạng thái thực tế | Mục tiêu |
|---|---|---|---|---|---|
| Must / nền tảng nội dung | US-00 — Chuyển nguồn một lần, có bộ dữ liệu đáng tin | FR-17 | D-03/D-12; quyền và người duyệt | Gói runtime toàn PDF đã có với provenance/QA; nhãn gộp/thiếu giữ nguyên nguồn, hiệu đính và nghiệm thu chưa xong | MVP 1.0; điều kiện phát hành |
| Must | US-01 — Vào đọc ngay với nội dung hợp lệ và có nguồn | FR-01/02/04/16 | US-00; gói được duyệt | Native 0.2.0-full đóng gói 66 sách/1.189 chương; chính văn/gói release và phục hồi/cập nhật chưa nghiệm thu | MVP 1.0 |
| Must | US-02 — Mở đúng sách–chương–câu | FR-03/07 | US-01; danh mục/biệt danh được duyệt | Đủ chương được loader test; UI mở Khải Huyền 22:21, Thi Thiên 119:176, Gióp 39:1–2 đạt; full AC/catalogue alias chưa nghiệm thu | MVP 1.0 |
| Must | US-03 — Tiếp tục đọc nơi đã dừng | FR-05 | US-02; lưu trữ native | Native lưu câu neo đã có; test store đạt, bộ vòng đời/upgrade UI chưa nghiệm thu | MVP 1.0 |
| Must / xuyên suốt | US-04 — Tác vụ cốt lõi dùng được offline | FR-06 | US-01/02/03/05/06/07/13 | 13 instrumentation đạt khi bật chế độ máy bay trên gói đầy đủ; chưa đủ bộ tác vụ/reboot AC-04.1 | MVP 1.0 |
| Must | US-05 — Tìm địa chỉ/từ tiếng Việt | FR-07/08 | US-01/02; D-07, tập truy vấn | Core xử lý nhãn gộp và tìm từ đã test; full corpus tìm ở background/cache, glossary/tiêu đề lẫn câu/hiệu năng còn mở | MVP 1.0 |
| Must | US-06 — Lưu và mở dấu trang | FR-09 | US-01/02; lưu trữ native | Native UI/AtomicFile đã có, store roundtrip/lỗi ghi đạt; đủ vòng đời/UI retry chưa nghiệm thu | MVP 1.0 |
| Must | US-07 — Hiển thị dễ đọc, có thể tiếp cận | FR-10 | US-01; thiết bị/OS chuẩn | Native chỉnh chữ/theme đã có; font hệ thống 200%/TalkBack chưa nghiệm thu | MVP 1.0 |
| Must | US-08 — Hiểu và quản lý dữ liệu cá nhân | FR-15 | US-06; chính sách backup/privacy | Native thông tin/xác nhận xóa và cấu hình no-backup đã có theo ADR-002; full AC còn mở | MVP 1.0 |
| Must | US-12 — Góp ý cải tiến ứng dụng | FR-18 | US-08; nơi nhận/API, người vận hành, retention | Giữ form đã duyệt; recipient đã chốt, Android/API code có theo ADR-006; Google activation và live email chưa nghiệm thu | MVP 1.0 |
| Must | US-13 — Một câu Kinh Thánh ở footer | FR-19 | US-00/01; pool chính văn đã duyệt | Native footer chọn từ gói đầy đủ, giữ nguyên đơn vị nhãn gộp; pool release/200% font và đủ AC chưa nghiệm thu | MVP 1.0 |
| Should / sau MVP | US-09 — Tô sáng và ghi chú riêng | FR-11/12 | US-06 và US-10 nếu được chọn | Chưa đưa vào MVP, chưa triển khai | Chưa phân bổ release |
| Should / sau MVP | US-10 — Xuất/nhập backup thủ công | FR-13 | US-06; schema/UUID/quyền tệp | Chưa đưa vào MVP, chưa triển khai | Chưa phân bổ release |
| Should / sau MVP | US-11 — Chia sẻ chính văn có nguồn | FR-14 | US-02; quyền trích dẫn D-03 | Chưa đưa vào MVP, chưa triển khai | Chưa phân bổ release |

US-04 hoàn tất sau khi các chức năng phụ thuộc đã có, đồng thời tác động thiết kế từ đầu. Không thể đóng một story chỉ vì đã có screen hoặc báo cáo browser “passed”; phải gắn bản build/gói, kết quả AC, lỗi còn mở và phạm vi bằng chứng.

## 2. Stories và acceptance criteria

### US-00 — Chuyển PDF một lần

Là chủ dự án, tôi muốn chuyển PDF đã cung cấp thành dữ liệu văn bản để ứng dụng đọc ổn định offline. Đây là công việc nội bộ, không phải tính năng nhập PDF cho người đọc. Kiểm tra chuyên sâu nằm ở [chuẩn bị nội dung](../04-architecture/content-preparation.md); giữ các mã PDF-AC lịch sử ở đó để liên kết, không định nghĩa lại một bộ tiêu chí cạnh tranh.

- **AC-00.1:** Xuất toàn bộ trang đã tiếp nhận thành TXT UTF-8 và dữ liệu từng trang có số trang nguồn, hash nguồn và manifest; giải mã được các đầu ra, đối chiếu tổng trang với nguồn; không lưu mật khẩu trong đầu ra/script/log. [FR-17; NFR-03; NFR-06]
- **AC-00.2:** Chỉ tách sách/chương/câu khi có bằng chứng; giữ tiêu đề/chú thích riêng với chính văn, truy được vị trí nguồn; trường hợp không chắc chắn có ngoại lệ, không đoán hoặc viết lại câu để làm chuỗi số đẹp hơn. [FR-17; FR-04; NFR-03; BR-01; BR-04]
- **AC-00.3:** Báo cáo kiểm tra toàn bộ ghi trang thiếu/rỗng, lỗi ký tự, nhãn chương/câu trùng/gián đoạn và tính toàn vẹn; tổng kiểm tra dựa trên chính PDF, không áp tổng sách/câu từ nguồn khác. [FR-17; NFR-03]
- **AC-00.4:** Trước đóng gói, người phụ trách nội dung đối chiếu chính văn, xử lý hoặc quyết định các ngoại lệ và duyệt phiên bản/checksum cụ thể cùng thông tin ấn bản/quyền; tệp trích được hoặc parser bảo toàn dòng không được tự coi là nội dung phát hành đã duyệt. [FR-17; FR-02; FR-04; NFR-03]
- **AC-00.5:** Bản Android sử dụng gói đã chuẩn bị; một người cài app không cần chọn/upload PDF, cung cấp mật khẩu hoặc chạy chuyển đổi để bắt đầu đọc. [FR-17; FR-01; FR-06]

### US-01 — Nội dung tin cậy, vào đọc ngay

Là người đọc, tôi muốn mở ngay bộ nội dung tiếng Việt hợp lệ và biết app sử dụng chính văn có nguồn. US-01 không được coi là xong khi các dữ kiện ấn bản/quyền còn chưa được duyệt. AC-01.2 giữ ID cũ nhưng đã sửa theo D-14/D-17: metadata nằm trong gói, không tái tạo mục Nguồn Kinh Thánh hoặc dòng trạng thái ở hộp câu.

- **AC-01.1:** Với bản cài sạch có gói lõi hợp lệ, mở lần đầu trong chế độ máy bay đưa người dùng vào màn đọc mà không đăng nhập, cấp quyền thông báo hoặc chờ xác thực mạng; phép đo khởi động của bản phát hành đáp ứng NFR-01 trên thiết bị chuẩn. [FR-01; FR-06; NFR-01; NFR-06]
- **AC-01.2:** Kiểm tra gói đã duyệt có tên/mã ấn bản, ngôn ngữ, nguồn, phiên bản, danh mục thực tế và ghi nhận/điều kiện quyền; đối chiếu cách ghi nhận trong bản phát hành với giấy phép đã xác minh. Cài đặt không có mục Nguồn Kinh Thánh riêng; hộp xem/lưu câu không có dòng “Kinh Thánh tiếng Việt · Bản nội dung đang thẩm định” hoặc dòng metadata tương đương. Chưa có giấy phép/cách ghi nhận được duyệt thì tiêu chí chưa đạt, không tự thêm trang thay thế. [FR-02; FR-15; NFR-03]
- **AC-01.3:** Danh mục, thứ tự sách, nhãn chương/câu, chính văn và chú thích/tiêu đề khớp nguồn chuẩn; tiêu đề/tóm tắt/ghi chú dạng mục hiển thị đậm đúng vị trí, không trộn vào chính văn; có so sánh toàn bộ gói theo NFR-03 và duyệt mẫu hiển thị những dạng đặc biệt. [FR-04; FR-17; NFR-03]
- **AC-01.4:** Gói thiếu/hỏng/sai phiên bản không được báo sẵn sàng hoặc kích hoạt; thử cập nhật thất bại giữ gói hợp lệ cũ và dữ liệu cá nhân, bản cài không có gói hợp lệ chỉ dẫn phục hồi thay vì hiển thị chính văn suy đoán. [FR-16; FR-01; NFR-07]
- **AC-01.5:** Khi gói mới không còn tham chiếu cá nhân và không có ánh xạ được duyệt, mục cá nhân vẫn được giữ, có trạng thái cần xử lý và không tự đổi sang câu/ấn bản khác; xác minh lại sau nâng cấp app/gói. [FR-16; FR-05; FR-09; NFR-04; NFR-07; BR-08]

- **AC-01.6:** Nhãn hiển thị trong trình cài APK và dưới biểu tượng là “Ngôi lời Bible Kinh Thánh”; kiểm tra application label của bản cài, không còn hậu tố Thử nghiệm; launcher hiển thị icon cuốn sách có chữ “Bible”, không dùng icon Android mặc định. [FR-01; FR-02]

### US-02 — Điều hướng đúng đoạn

Là người đọc, tôi muốn chọn sách–chương–câu để đến đúng đoạn cần đọc.

- **AC-02.1:** Chọn sách, chương và câu hợp lệ mở đúng ấn bản/câu; câu đích nằm trong vùng nhìn thấy và nhận biết được. Thử trên tập địa chỉ chuẩn bao phủ các dạng nhãn của gói, không chỉ bốn chương mẫu. [FR-03; FR-07]
- **AC-02.2:** Giữa hai nút Chương trước/Chương sau hiển thị “Chương N” đúng chương đang đọc. Ở cuối một sách, chuyển chương sau mở chương đầu sách tiếp theo theo danh mục; chuyển ngược tương ứng. Tại đầu/cuối toàn bộ nội dung, điều khiển vượt biên không hoạt động và không tạo địa chỉ ngoài gói. [FR-03; BR-01]
- **AC-02.3:** Tham chiếu không tồn tại nêu phần không hợp lệ, giữ nội dung nhập để sửa và giữ đoạn đang đọc; không mở chương/câu gần nhất để thay thế. [FR-07]
- **AC-02.4:** Kiểm đủ66mã theo book-abbreviations.csv, mã thường/hoa/có khoảng trắng như1CO/1 CO đều mở đúng sách; tên sách UI ở Đọc/picker/kết quả/Đã lưu/sheet/footer và lỗi có tên sách hiển thị Tên (MÃ), raw/IDs không đổi. Tên viết tắt/không dấu chỉ giải theo danh mục được duyệt; tập alias mơ hồ hiển thị lựa chọn sách và chỉ điều hướng sau khi người dùng chọn. [FR-07; BR-06]

- **AC-02.5:** Mở dropdown tại màn Đọc vào “Chọn đoạn” với ô tìm tên sách; chọn sách → chương → câu. Sau khi chọn sách hiện tại, chương đang đọc được đánh dấu và nằm trong vùng nhìn thấy kể cả chương119. Quay lại giữ truy vấn; không đổi đoạn trước khi chọn câu. D-20 thay hành vi vào thẳng lưới chương tại D-18. D-22: hiển thị đồng thời ba bước 1 Sách, 2 Chương, 3 Câu, đánh dấu bước hiện tại; không dùng nhãn1/3,2/3,3/3. [FR-03; FR-07]

### US-03 — Tiếp tục đọc

Là người đọc, tôi muốn quay lại đoạn đang đọc để tiếp tục mà không tìm lại.

- **AC-03.1:** Sau khi rời màn đọc hoặc đưa app về nền, đóng/đóng cưỡng bức và mở lại, ấn bản/chương/câu neo đã lưu được khôi phục; chạy lại sau nâng cấp trong bộ thử vòng đời và không mất vị trí đã báo lưu. [FR-05; NFR-04]
- **AC-03.2:** Đổi cỡ chữ hoặc xoay màn hình giữ câu neo nhìn thấy; không yêu cầu giữ nguyên tọa độ pixel, không tự nhảy sang chương khác. [FR-05; FR-10; NFR-05]
- **AC-03.3:** Khi chưa có lịch sử, mở chương đầu sách đầu của danh mục gói được duyệt; từ đó người đọc luôn mở được bộ chọn để đến đoạn khác. [FR-05; FR-03]

### US-04 — Sử dụng offline

Là người không có mạng ổn định, tôi muốn đọc và tìm đoạn có trên máy bất cứ lúc nào. Gửi góp ý thật cần mạng; lỗi góp ý không được chặn các tác vụ này.

- **AC-04.1:** Với gói lõi hợp lệ, bật chế độ máy bay và khởi động lại thiết bị; chọn sách/chương/câu, tìm địa chỉ/từ khóa, xem/thêm/xóa dấu trang, đổi hiển thị và xem footer đều thành công trên bản Android. [FR-06; FR-19]
- **AC-04.2:** Tác vụ đọc không chờ timeout mạng hoặc xác thực online trước khi hiển thị nội dung cục bộ hợp lệ; quan sát lưu lượng và thử khi dịch vụ bên ngoài không đáp ứng. [FR-06; FR-01; NFR-06]
- **AC-04.3:** Chức năng cần mạng như gửi góp ý thông báo đúng khi không gửi được, giữ bản đang soạn trong phiên để thử lại và cho quay về đọc offline; không có trạng thái gửi thành công giả hoặc khóa toàn bộ app. [FR-06; FR-18]
- **AC-04.4:** Nếu US-09 được chọn vào một release tương lai, tạo/sửa/xóa ghi chú/tô sáng cũng phải được thử sau đóng/mở lại trong chế độ máy bay; tiêu chí này là điều kiện tương lai, không thêm US-09 vào MVP. [FR-06; FR-11; FR-12; NFR-04]

### US-05 — Tìm kiếm tiếng Việt

Là người chỉ nhớ địa chỉ hoặc vài từ, tôi muốn tìm đoạn tương ứng mà không cần gõ đúng dấu tiếng Việt.

- **AC-05.1:** Với tập truy vấn được duyệt gồm hoa/thường, có/không dấu, Unicode tổ hợp/dựng sẵn và đ/d, các cặp tương đương trả cùng tập tham chiếu trong chế độ tìm không dấu. [FR-08; FR-07; BR-04; BR-05]
- **AC-05.2:** Trong chế độ giữ dấu, chỉ bỏ qua hoa/thường và chuẩn hóa Unicode; các trường hợp có/không dấu không bị gộp ngoài quy tắc đã duyệt. [FR-08; BR-04; BR-05]
- **AC-05.3:** Truy vấn nhiều từ trả câu chứa đủ từ hoàn chỉnh, không bắt buộc đúng thứ tự; không trả câu chỉ khớp một phần từ hoặc cần ghép nội dung qua hai câu. [FR-08; BR-05]
- **AC-05.4:** Kết quả ưu tiên cụm liền nhau/đúng thứ tự, sau đó các câu chỉ đủ từ; trong mỗi nhóm giữ thứ tự sách–chương–câu, có địa chỉ/mã ấn bản và trích đoạn nguyên văn; chọn kết quả đến đúng câu, quay lại giữ truy vấn và vị trí danh sách. [FR-08; FR-07; BR-06]
- **AC-05.5:** Truy vấn trống, địa chỉ sai hoặc không kết quả có thông báo phù hợp; giữ truy vấn/focus để sửa bằng bàn phím. Khi nhập giá trị có đúng một nút X xóa nhanh; xóa chỉ ô nhập, giữ lịch sử. Khi truy vấn trống hiển thị tối đa3truy vấn đã tìm gần nhất; không có lịch sử ẩn cả tiêu đề/gợi ý. Enter/check, mở kết quả hoặc chọn lịch sử lưu/đưa truy vấn lên đầu, không trùng hoa/thường/khoảng trắng; chỉ lưu3mục xuống máy và giữ sau khởi động lại. Không lưu từng ký tự, truy vấn rỗng hoặc ghi thành công giả khi lỗi. Chạm lịch sử điền ô và tìm thật. Xóa dữ liệu cá nhân xóa cả lịch sử; schema1 cũ không có trường lịch sử vẫn đọc được. D-23 thay gợi ý cố định D-22. Lời gợi ý theo trạng thái không dấu, không tạo kết quả giả. D-22 thay yêu cầu bỏ X tại D-18. [FR-08; FR-07]
- **AC-05.6:** Với đủ gói lõi, 1.000 dấu trang và tập truy vấn/thiết bị chuẩn đã ghi, phép đo 30 lượt mỗi tác vụ đáp ứng NFR-02 cho tìm kiếm và chuyển chương; bộ kết quả mong đợi phải được người nội dung duyệt. [FR-08; FR-03; NFR-02]

- **AC-05.7:** Tìm từ khóa tô nền vàng và in đậm các từ khớp theo cùng chế độ dấu/token của engine, gồm chữ đ và Unicode tổ hợp; không sửa text gốc, không tô một phần từ không khớp. Truy vấn địa chỉ không tô các từ giả trong chính văn. [FR-08; BR-04; BR-05]

### US-06 — Dấu trang

Là người đọc, tôi muốn lưu một câu và mở lại dễ dàng. Dấu trang không sửa chính văn.

- **AC-06.1:** Thêm dấu trang offline rồi đóng/mở app vẫn thấy mục đó trong Đã lưu; mở lại đúng ấn bản/câu, xác minh trong bộ thử nền/đóng cưỡng bức/nâng cấp. [FR-09; FR-06; NFR-04]
- **AC-06.2:** Thêm cùng tham chiếu hai lần không tạo bản ghi trùng; xóa dấu trang không sửa chính văn hoặc xóa mục cá nhân khác. [FR-09; BR-02]
- **AC-06.3:** Chỉ báo lưu/bỏ dấu trang thành công khi ghi được; khi storage bị chặn/hết dung lượng không mất mục cũ hoặc hiện trạng thái sai, có thông báo và Thử lại áp dụng đúng thay đổi đang chờ. [FR-09; NFR-04]

- **AC-06.4:** Chạm một câu trên màn Đọc mở popup đúng tên sách/chương/nhãn câu, nội dung và nút Lưu dấu trang; lưu xong mở lại được ở Đã lưu. Helper giữ nguyên copy `Chạm vào câu để lưu dấu trang, hoặc chọn “Lưu câu”.` trong khung nền mềm/bo góc, icon bookmark và X có nhãn Ẩn hướng dẫn lưu câu như prototype; X hoặc lưu/bỏ dấu trang thành công ẩn và lưu tùy chọn qua lần mở sau, ghi thất bại không báo đã ẩn. Giữ header item để đọc tiếp không sai câu; lối Lưu câu vẫn hoạt động, không có dòng metadata bị bỏ. [FR-09; FR-02; NFR-05]

### US-07 — Hiển thị dễ đọc

Là người đọc, tôi muốn chỉnh chữ/giao diện để đọc thoải mái trên thiết bị của mình.

- **AC-07.1:** Bảng Aa có mô tả, khung câu xem trước/địa chỉ, cỡ chữ theo sp, A−/slider/A+ trong16–40, ba ô icon Sáng/Tối/Theo máy với lựa chọn hiện tại và nút Xong như prototype; không dùng danh sách radio dọc. Số thứ tự câu đậm và tăng1sp so với labelSmall trước D-20 (12→13sp mặc định theo Theme.kt), hỗ trợ scale hệ thống. Thay cỡ chữ hoặc sáng/tối/theo hệ thống có hiệu lực ngay sau thao tác hợp lệ và được lưu qua lần mở sau; thử lỗi ghi không báo lựa chọn đã lưu khi chưa ghi được. [FR-10; NFR-04]
- **AC-07.2:** Với font hệ thống 200% trên thiết bị Android chuẩn, đọc và các tác vụ điều hướng/tìm/lưu/Cài đặt/Góp ý vẫn dùng được, không cắt chính văn hoặc che nút chính; kiểm tra màn hẹp và bàn phím. [FR-10; FR-18; NFR-05]
- **AC-07.3:** TalkBack đọc chính văn và nhãn điều khiển theo thứ tự hợp lý; nút icon có nhãn, modal khóa nền và trả focus, lỗi/dấu trang không chỉ biểu đạt bằng màu; vùng chạm theo đặc tả UX không chồng lấn. [FR-10; FR-03; FR-09; NFR-05]

### US-08 — Quản lý dữ liệu cá nhân

Là người đọc, tôi muốn biết dữ liệu nằm ở đâu và xóa dữ liệu trên máy khi cần.

- **AC-08.1:** Thông tin dữ liệu giải thích đúng dữ liệu cục bộ, giới hạn khôi phục khi gỡ/đổi máy và cấu hình backup hệ điều hành đã chọn; không hứa đồng bộ. Rà soát cấu hình native phù hợp thông báo và vùng dữ liệu riêng của app. [FR-15; NFR-08; BR-09]
- **AC-08.2:** Xóa dữ liệu yêu cầu xác nhận nêu đúng phạm vi; Hủy giữ nguyên dữ liệu, xác nhận xóa dấu trang/vị trí đọc và ghi chú/tô sáng nếu release tương lai có chúng, nhưng không xóa chính văn. Khi ghi/xóa lỗi không báo thành công hoặc làm mất dữ liệu ngoài giao dịch. [FR-15; NFR-08; NFR-04]
- **AC-08.3:** Rà soát quyền, log, analytics và lưu lượng mạng của bản phát hành không thấy chính văn, ghi chú, tham chiếu đọc hoặc truy vấn tìm trong log mặc định; đọc không yêu cầu danh bạ/vị trí/micro. D-27: không có luồng gửi Góp ý hoặc payload trong app. [FR-15; FR-18; NFR-06; BR-12]

- **AC-08.4:** Sheet Về Ngôi lời hiển thị đúng ba đoạn nội dung PO cung cấp tại UX spec (tên app, trích dẫn2Tê2:1~3, lời giới thiệu), xem được bằng cuộn và đóng được; không tự thay từ trong nội dung đã yêu cầu. [FR-15]

### US-09 — Tô sáng và ghi chú, sau MVP

Là người học Kinh Thánh, tôi muốn ghi lại suy ngẫm riêng tại một câu/đoạn. Story này chưa được chọn vào MVP; các AC giữ để bảo toàn yêu cầu tương lai.

- **AC-09.1:** Khi story được chọn, chọn câu/dải câu liên tiếp cùng chương để thêm/đổi/xóa tô sáng; mở lại giữ đúng tham chiếu/màu và không sửa chính văn. [FR-11; NFR-04]
- **AC-09.2:** Tạo/sửa/xóa ghi chú offline, mở lại đúng nội dung sau khi báo lưu; Hủy không thay bản đã lưu, thử vòng đời không mất dữ liệu đã xác nhận. [FR-12; NFR-04]
- **AC-09.3:** Khi ghi chú không lưu được, trình soạn thảo không tự đóng hoặc báo thành công; giữ nội dung để người dùng thử lại hoặc sao chép. [FR-12; NFR-04]
- **AC-09.4:** Ghi chú riêng tư mặc định, không công khai/chia sẻ kèm câu nếu chưa có thao tác chủ động; chỉ phát hành ghi chú cùng US-10 và mô tả giới hạn backup. [FR-12; FR-13; NFR-08]

### US-10 — Xuất/nhập backup, sau MVP

Là người có dữ liệu cá nhân, tôi muốn tạo bản sao và nhập lại khi chuyển thiết bị. Chưa có đồng bộ tự động trong story này.

- **AC-10.1:** Xuất rồi nhập trên bản cài sạch phục hồi tương đương các dấu trang/tô sáng/ghi chú/cài đặt có trong tệp, giữ mã ấn bản/tham chiếu/UUID. [FR-13; BR-02; BR-10]
- **AC-10.2:** Tệp có phiên bản định dạng và không chứa toàn văn Kinh Thánh; trước xuất, thông báo tệp chứa dữ liệu riêng tư và cho chọn nơi lưu. [FR-13; NFR-08; BR-11]
- **AC-10.3:** Trước nhập hiển thị số mục mới/trùng/xung đột/thiếu ấn bản; cùng UUID/cùng dữ liệu bỏ qua, cùng UUID/khác dữ liệu giữ cả hai và đánh dấu bản nhập theo BR-10. [FR-13; BR-10]
- **AC-10.4:** Tệp hỏng/không tương thích/tham chiếu không hợp lệ được phát hiện trước ghi; Hủy/nhập lỗi giữ dữ liệu hiện có, nhập lại tệp không nhân bản mục giống nhau. [FR-13; NFR-04; BR-10]
- **AC-10.5:** Mục có ấn bản chưa cài vẫn được giữ và báo cần nội dung tương ứng, không tự chuyển ấn bản; kiểm tra đây là khôi phục thủ công. [FR-13; BR-03; BR-11]

### US-11 — Chia sẻ có nguồn, sau MVP

Là người đọc, tôi muốn chia sẻ đoạn chính văn có địa chỉ để người nhận biết nguồn. Chỉ triển khai sau khi có quyền trích dẫn phù hợp.

- **AC-11.1:** Khi quyền trích dẫn được xác minh, chọn đoạn/chia sẻ tạo đúng chính văn, địa chỉ, mã ấn bản và ghi nhận nguồn theo yêu cầu giấy phép. [FR-14; FR-02]
- **AC-11.2:** Nếu giấy phép có giới hạn, nội dung xuất không vượt giới hạn đã cấu hình và thao tác không được hỗ trợ có giải thích rõ; không tự bỏ nguồn để chia sẻ. [FR-14; FR-02]
- **AC-11.3:** Xem trước chỉ chứa nội dung đã chọn, không kèm ghi chú/dấu trang/lịch sử; Hủy share sheet không thay dữ liệu cá nhân. [FR-14; NFR-06; BR-12]

### US-12 — Liên hệ góp ý bằng email ngoài ứng dụng

Là người đọc, tôi muốn xem địa chỉ email hỗ trợ mà không điền hoặc gửi thông tin trong app. D-27 thay yêu cầu form, giữ US/AC IDs; nội dung cũ được bảo toàn trong snapshot docs1.1.8. Priority Must; dependency privacy copy; target MVP1.0; triển khai Android xem evidence release-preparation, chưa nghiệm thu public release.

- **AC-12.1:** Từ Cài đặt mở Góp ý và thấy đúng câu “Cảm ơn bạn đã góp ý, mọi chi tiết có thể gửi mail về địa chỉ anhtt.coder@gmail.com”. [FR-18; FR-15]
- **AC-12.2:** Mục này không có ô nhập email/nội dung, lựa chọn loại, bộ đếm hoặc validation form. [FR-18; NFR-06]
- **AC-12.3:** Đóng/mở mục và quay về đọc được mà không nhập dữ liệu, không có draft góp ý phải lưu. [FR-18; FR-06]
- **AC-12.4:** Không có nút Gửi góp ý, trạng thái đang gửi/receipt/thành công hoặc action mở mail app; chạm/mở/đóng không truyền payload ra ngoài. [FR-18]
- **AC-12.5:** Mục liên hệ và đọc/tìm/lưu vẫn hoạt động offline; bản Android không cần quyền INTERNET cho scope này. [FR-18; FR-06]
- **AC-12.6:** Thông tin quyền riêng tư phân biệt dữ liệu đọc local và thư người dùng tự soạn ngoài app; không tự đính kèm lịch sử/dấu trang/truy vấn/chính văn. Policy/retention thư hỗ trợ được review riêng trước public. [FR-18; NFR-06; NFR-08; BR-09; BR-12]

### US-13 — Câu Kinh Thánh ở footer

Là người đọc, tôi muốn thấy một câu Kinh Thánh tại cuối Cài đặt kèm địa chỉ đầy đủ. Mỗi lần rời tab khác để vào Cài đặt hiển thị một câu mới so với lần liền trước; khi đang ở trang giữ ổn định. D-18 thay cadence theo phiên cũ, giữ lịch sử ở snapshot1.0.1.

- **AC-13.1:** Footer có đúng một câu đầy đủ từ gói chính văn được duyệt, tên sách/chương/số hoặc nhãn câu tương ứng; so khớp text và địa chỉ, không chế tác trích dẫn hoặc dùng câu/địa chỉ của hai nguồn khác nhau. [FR-19; FR-04; NFR-03]
- **AC-13.2:** Với các đầu vào ngẫu nhiên kiểm soát được trong kiểm thử, có thể chọn các câu khác nhau trong pool hợp lệ và luôn nhận một đơn vị có địa chỉ; không cố định một câu hoặc lấy dữ liệu ngoài gói. [FR-19]
- **AC-13.3:** Trong cùng phiên app, chuyển từ tab khác vào Cài đặt chọn câu khác lần Cài đặt vừa trước nếu có nhiều đơn vị. Chạm lại tab đang chọn, mở/đóng sheet hoặc đổi chữ/theme tại Cài đặt không chọn lại. Pool một đơn vị không gây lỗi/vòng lặp; không cần đóng app để đổi câu. [FR-19; FR-10]
- **AC-13.4:** Footer vẫn đọc được offline; trên màn hẹp/font hệ thống 200%, toàn văn và địa chỉ xem được bằng cuộn nội dung, không bị cắt mất hoặc che điều hướng và không phát sinh yêu cầu mạng. [FR-19; FR-06; NFR-05]

## 3. Liên kết kiểm chứng và giới hạn bằng chứng

Các test browser đã có được đăng ký bằng TEST-P-001–025 và TEST-F-001–004 trong [kiểm chứng](../06-quality/verification.md). Các nhóm nghiệm thu Android/nội dung TEST-A-001–015 vẫn **NOT_RUN** ở phạm vi đầy đủ. Bằng chứng 46 test của bản `0.1.0-sample` nằm tại [archive lịch sử](../../reports/history/android-0.1.0-sample.manifest.json). Kết quả **31 JVM + 31 Python + 13 instrumentation đạt** của `0.2.0-full` được quản lý riêng trong [báo cáo Android](../06-quality/android-foundation.md) và [registry](../06-quality/test-registry.json). Run full đầu có lỗi test do chia sẻ vị trí đọc, được giữ tại [manifest run lỗi](../../reports/history/android-0.2.0-full-run1-failed.manifest.json); test isolation được sửa rồi chạy lại đạt, không xóa hoặc chuyển run lỗi thành đạt. Không dùng số case thành phần để tự đóng nhóm nghiệm thu rộng hơn.

| Nhóm story | Kiểm tra dự kiến cần cho nghiệm thu | Giới hạn hiện tại |
|---|---|---|
| US-00/01 | TEST-A-010, TEST-A-001/002/009/013 | Runtime toàn PDF đã có; chính văn/quyền/gói release chưa duyệt, tiêu đề/chú dẫn lẫn câu còn mở |
| US-02/03/05 | TEST-A-003/004/005/013 | Nhãn gộp/gap có core test; alias đầy đủ, vòng đời, tách chú dẫn và hiệu năng chưa nghiệm thu |
| US-04 | TEST-A-015 và TEST-A-001 | Run instrumentation đầy đủ theo QA riêng; chưa kiểm đủ reboot/toàn bộ tác vụ với gói lõi |
| US-06/07/08 | TEST-A-006/007/008/014 | 6 store test native đạt; không thay bộ UI retry/lifecycle/TalkBack/system200% |
| US-12 | TEST-A-011/014 | D-27: contact-only; kết quả mới trong hồ sơ release-preparation, không dùng test form lịch sử chứng minh phạm vi mới |
| US-13 | TEST-A-012/015 | Core random/reference và hiện diện footer native đã test; gói được duyệt/font200% còn mở |
| US-09/10/11 | Chưa phân bổ test release vì ngoài MVP | Chỉ có AC tương lai, không được đánh dấu đạt |

## 4. Điều kiện sẵn sàng và hoàn thành

Một story sẵn sàng triển khai khi FR/AC được dẫn đúng baseline, luồng và trạng thái lỗi được hiểu, dữ liệu mẫu/nguồn đủ cho phần việc, phụ thuộc kỹ thuật đã có quyết định hoặc nhiệm vụ giải quyết cụ thể. Nội dung phát hành cần quyền/người duyệt; tìm kiếm cần tập truy vấn chuẩn; hiệu năng/tiếp cận cần thiết bị; mục liên hệ cần copy/địa chỉ công khai và chính sách thư hỗ trợ ngoài app. Có thể thực hiện phần không phụ thuộc trong khi chờ, nhưng không được đánh dấu tiêu chí bị chặn là đạt.

Đóng story chỉ khi implementation được chỉ ra bằng file/revision, tất cả AC áp dụng được kiểm tra trên phạm vi phù hợp, kết quả gắn build/checksum dữ liệu, lỗi còn lại được nêu rõ và không còn lỗi chặn. Release MVP cần toàn bộ Must, NFR áp dụng, gói nội dung/quyền, privacy/backup, kiểm thử offline/tiếp cận/vòng đời, mục liên hệ tĩnh đúng D-27 và chính sách hỗ trợ ngoài app theo [lộ trình](../05-delivery/platform-and-roadmap.md). Chỉ người có thẩm quyền mới nghiệm thu UAT/phê duyệt phát hành.

Không tự thêm Should, sửa AC để làm test hiện tại xanh hoặc đổi mục tiêu release mà không đánh giá tác động. Thay đổi sau NL-REQ-1.0 đi qua [quản lý thay đổi](../00-governance/change-control.md); giữ ID và lịch sử, cập nhật truy vết hai chiều tới UX, code, test, feedback và release.
