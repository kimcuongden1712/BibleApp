# Thiết kế UX và bàn giao mockup Ngôi lời

Phiên bản 0.3 | 25/10/2026 | Tên chính thức: **Ngôi lời: Bible Kinh Thánh**

Bản prototype đã sửa theo đánh giá UX; kết quả và các phần chưa thể đồng bộ Figma được ghi tại [nhật ký bản sửa](09-cap-nhat-thiet-ke-sau-ux-review.md).

Cập nhật theo yêu cầu tiếp theo của chủ dự án: [Cài đặt, Góp ý và câu Kinh Thánh ở footer](10-cai-dat-gop-y-va-cau-kinh.md). Yêu cầu mới này thay thế mô tả màn nguồn trong thiết kế ban đầu.

Người dùng đã chấp nhận hướng yêu cầu và chuyển sang thiết kế prototype. Tài liệu này mô tả quyết định thiết kế ban đầu để đánh giá, chưa phải kết quả kiểm thử người dùng hoặc ứng dụng mobile đã triển khai.

Nguồn yêu cầu: [Yêu cầu sản phẩm](01-yeu-cau-san-pham.md), [Product backlog](03-product-backlog.md). Token máy đọc được: [design/tokens.json](../design/tokens.json). Bản bàn giao và hướng dẫn review: [Mockup / prototype](../design/README.md).

## 1. Hướng thiết kế

**Quiet editorial:** cảm giác một trang sách dễ đọc, bình tĩnh, có chiều sâu. Nền giấy ấm, điểm nhấn xanh rừng, chính văn serif và điều khiển sans. Nội dung chiếm ưu tiên; khoảng trắng giúp người đọc theo dõi từng câu.

- Mở ứng dụng vào Đọc; bốn tab có nhãn luôn thấy: **Đọc / Tìm kiếm / Đã lưu / Cài đặt**.
- Tiêu đề sách/chương là bộ chọn chính; thao tác chỉnh chữ ở đầu màn hình; chuyển chương ở cuối phần đọc.
- Một bản nội dung duy nhất trong MVP; không có bộ chọn bản dịch hoặc mục Nguồn Kinh Thánh trong Cài đặt theo yêu cầu mới.
- Không thêm đăng nhập, bảng thành tích, chuỗi ngày đọc, audio, micro, AI hoặc khu cộng đồng vào điều hướng MVP.
- Tên ngắn trong app là **Ngôi lời**. Dùng đúng chữ “lời” viết thường theo tên đã chốt.

Nguồn văn bản minh họa được lấy từ dữ liệu PDF đã trích, còn chờ hiệu đính. Không gán nhãn “2010”, tên nhà phát hành hoặc một bản dịch chính thức khi chưa xác minh. Chú thích về dữ liệu mẫu đặt ở bối cảnh review thiết kế; không đưa thông tin pipeline kỹ thuật vào luồng đọc của sản phẩm.

## 2. Hệ thống thị giác

| Nhóm | Quyết định |
|---|---|
| Nền sáng | Giấy `#F7F4ED`, surface `#FFFEF9` |
| Màu chính | Xanh rừng `#1F4B3E`; chữ trên màu chính `#FFFEF9` |
| Chữ | Mực `#233A32`; chữ phụ `#5C6B62` |
| Nền tối | `#14241E`, surface `#1C3027`, chữ `#E8EDE7` |
| Chính văn | Noto Serif khi có font phù hợp; Times New Roman/serif làm fallback; mặc định khoảng 20/36, thử đến 40 px |
| Giao diện | Noto Sans hoặc Segoe UI/Arial fallback; nội dung điều khiển 16/24 |
| Lưới khoảng cách | Cơ sở 4; các bước chính 8, 12, 16, 20, 24, 32, 40, 48 |
| Khung tham chiếu | 390 × 844 logical px; kiểm tra thêm 320 × 640 và 360 × 640; trang review thích ứng chiều cao |
| Khoảng lề | 24 mỗi bên; có thể giảm còn 20 ở màn hẹp |
| Vùng chạm | Tối thiểu 48 × 48 trong bản web thử; hàng thiết lập thường 56 trở lên; dùng đơn vị nền tảng đúng khi xây app native |
| Chuyển động | Sheet 180 ms, đổi trạng thái 120 ms; tắt chuyển động khi người dùng yêu cầu giảm motion |

Các giá trị là baseline thiết kế. Lập trình viên sử dụng safe area thực tế của nền tảng, không đóng cứng kích thước thanh hệ thống theo hình mockup. Token màu có ý nghĩa ngữ nghĩa cho sáng/tối; trạng thái chọn phải có hình/dấu hoặc chữ đi kèm.

## 3. Tám frame chính để review

| Frame | Nội dung và hành động chính | Trạng thái bổ sung |
|---|---|---|
| F-01 — Đọc sáng | Tên Ngôi lời; địa chỉ hiện tại có mũi tên mở picker; nút chỉnh chữ; thông tin nội dung/offline nhẹ; chương và chính văn | Câu được chọn; hành động Lưu dấu trang; toast xác nhận |
| F-02 — Chọn đoạn | Bottom sheet sách → chương → câu; nhãn bước hiện tại, quay lại, đóng; tìm tên sách; lưới số | Chọn hiện tại; danh mục dài cuộn; mục không có trong mẫu prototype |
| F-03 — Tìm kiếm | Ô tìm “Tên sách, địa chỉ hoặc từ khóa”; ví dụ; chế độ không dấu; kết quả có địa chỉ và trích đoạn | Đang nhập; kết quả theo địa chỉ/từ khóa; địa chỉ không hợp lệ |
| F-04 — Đã lưu | Danh sách dấu trang, địa chỉ, trích đoạn và hành động xóa; chạm mở đúng câu | Rỗng; lưu thất bại; thao tác lặp không tạo bản sao |
| F-05 — Hiển thị | Mẫu xem trước, cỡ chữ, sáng/tối/theo hệ thống; lựa chọn có nhãn rõ | Chữ lớn; tối; trạng thái đã chọn |
| F-06 — Đọc tối | Cấu trúc và thứ tự thông tin giống F-01; đổi token màu theo dark | Câu chọn/dấu trang vẫn nhận biết được |
| F-07 — Không có kết quả | Giữ truy vấn, giải thích ngắn, cho sửa hoặc xóa truy vấn | Chuyển thể cùng hệ thống thành Đã lưu rỗng, có nút “Bắt đầu đọc” |
| F-08 — Cài đặt / Thông tin | Hiển thị, dữ liệu cá nhân, Góp ý, thông tin ứng dụng; footer một câu ngẫu nhiên kèm sách chương:câu | Xác nhận xóa dữ liệu; footer ổn định trong phiên |
| F-09 — Góp ý | Loại góp ý, nội dung 10–2.000 ký tự, email tùy chọn; nút gửi | Kiểm tra dữ liệu; giữ bản soạn khi đóng; xem trước trung thực trong prototype, chưa gửi thật |

Frame F-02 có ba trạng thái liên tiếp, không phải ba tab cố định của ứng dụng. Các frame trạng thái có thể xuất thêm trong file thiết kế; không có nghĩa thêm tính năng ngoài MVP.

## 4. Luồng tương tác

### Đọc và chọn đoạn

1. Mở app vào vị trí đọc gần nhất; chưa có lịch sử thì vào chương đầu của sách đầu thuộc gói đã duyệt.
2. Chạm tên sách/chương mở sheet. Chọn sách → chương → câu; quay lại một bước không mất lựa chọn trước đó.
3. Chọn câu hợp lệ thì đóng sheet, mở đúng chương và đưa câu đích vào vùng nhìn thấy. Dấu chọn là tạm thời để nhận biết đích.
4. Đóng sheet bằng nút đóng hoặc nền che giữ nguyên đoạn đang đọc; không áp dụng lựa chọn chưa hoàn tất.
5. Chương trước/sau đi theo danh mục nguồn; tại đầu/cuối gói, vô hiệu hóa hành động vượt biên và vẫn giữ nhãn dễ hiểu.

### Chọn câu và lưu

Chạm một câu làm rõ trạng thái chọn và mở hành động **Lưu dấu trang**. Không dùng long press làm cách duy nhất. Người dùng kích hoạt hành động có nhãn để lưu; hiện trạng thái **Đã lưu dấu trang** khi thành công. Câu đã lưu có dấu nhận biết và hành động **Bỏ dấu trang**. Xóa dấu trang không sửa chính văn.

Khi phải cuộn để đọc, thanh hành động không che câu được chọn. Nút đóng hoặc chọn câu khác thoát trạng thái chọn. Danh sách Đã lưu mở lại đúng tham chiếu; thao tác trở lại giữ vị trí đọc hợp lý.

### Tìm kiếm

Ô tìm luôn có nhãn truy cập được. Placeholder minh họa cú pháp, không thay thế nhãn. Tìm bằng địa chỉ trả đúng đích; tìm bằng từ khóa hiển thị địa chỉ và trích đoạn nguyên văn. Nếu prototype chỉ có bộ mẫu nhỏ, giới hạn đó được ghi rõ trong phần review/handoff; không thể hiện kết quả mẫu như tìm toàn bộ Kinh Thánh.

Chế độ **Không phân biệt dấu** có trạng thái chọn và mô tả ngắn; quy tắc đ/d và các từ khóa hoàn chỉnh theo BR-05. Khi chưa nhập, gợi ý một địa chỉ và một từ khóa mẫu thay vì danh sách giả. Quay lại từ câu đích giữ truy vấn và vị trí kết quả.

| Tình huống | Copy đề xuất | Hành động |
|---|---|---|
| Không có kết quả | “Chưa tìm thấy kết quả” / “Thử đổi từ khóa hoặc kiểm tra tên sách, chương và câu.” | Giữ ô nhập, cho sửa hoặc xóa |
| Địa chỉ sai | “Địa chỉ này chưa hợp lệ” / “Kiểm tra lại tên sách, chương và câu.” | Không chuyển đến câu gần nhất |
| Đã lưu rỗng | “Giữ lại những câu bạn muốn đọc lại” / “Chạm một câu khi đọc để lưu dấu trang.” | “Bắt đầu đọc” |
| Gói nội dung lỗi | “Chưa thể mở nội dung” / “Dữ liệu trên thiết bị cần được khôi phục.” | “Thử lại”; “Xem thông tin” theo khả năng thực tế |
| Lưu thất bại | “Chưa lưu được dấu trang. Hãy thử lại.” | Giữ câu chọn; không hiển thị đã lưu |
| Xóa dữ liệu | “Xóa dữ liệu cá nhân?” / “Dấu trang và vị trí đọc trên thiết bị sẽ bị xóa. Nội dung Kinh Thánh vẫn được giữ.” | “Hủy” mặc định; “Xóa dữ liệu” |

Copy lỗi được chỉnh theo nguyên nhân thật khi triển khai. Prototype không gửi báo lỗi hoặc dữ liệu người dùng ra ngoài.

### Hiển thị và dữ liệu

Cỡ chữ cập nhật trên mẫu xem trước và nội dung đọc, giữ câu neo. Sáng/tối/theo hệ thống là ba lựa chọn có nhãn; không dựa riêng biểu tượng mặt trời/mặt trăng. Với chữ hệ thống 200%, các hàng điều khiển tăng chiều cao hoặc xuống dòng.

Thông tin nguồn có tên/phiên bản bản dịch và ghi nhận quyền khi đã xác minh. Bản thử dùng trạng thái “Thông tin bản dịch đang được xác minh” ở trang Thông tin thay vì tạo metadata. Trang dữ liệu nói rõ lưu trên thiết bị và giới hạn khôi phục khi đổi máy; không hứa đồng bộ. Nếu prototype dùng bộ nhớ trình duyệt, ghi giới hạn này trong tài liệu review, không mô tả đó là cơ chế lưu của ứng dụng mobile cuối cùng.

## 5. Component và tổ chức Figma

Page đề xuất: `00 · Brief`, `01 · Foundations`, `02 · Components`, `03 · Screens`, `04 · Prototype`, `05 · States & handoff`.

| Component | Variant / thuộc tính |
|---|---|
| AppBar | Reader / title; action hiển thị; back; nội dung địa chỉ |
| BottomNav / NavItem | Đọc / Tìm kiếm / Đã lưu / Cài đặt; selected / default |
| Button | Primary / secondary / destructive / icon; default / pressed / focus / disabled |
| Verse | Default / selected / saved; number, text, bookmark indicator |
| ReadingReference | Book, chapter; picker trigger; trạng thái hiện tại |
| Sheet | Book / chapter / verse / appearance; close; back; safe area |
| BookRow / NumberCell | Default / selected / disabled; nhãn truy cập đầy đủ |
| SearchField | Empty / focused / populated / error; clear action |
| SearchResult / SavedRow | Reference, text, selected; save/remove action |
| EmptyState / InlineError | Title, description, optional action; không dùng minh họa chiếm diện tích lớn |
| SettingsRow | Label, value, supporting text, trailing action; destructive variant |
| ConfirmationDialog / Toast | Nội dung ngắn; action có nhãn; toast không che điều khiển |

Handoff dùng auto layout dọc cho màn hình; nội dung đọc/list là vùng cuộn, app bar và bottom navigation gắn cạnh trong khung. Chiều cao nội dung là hug; nút/hàng có min height; ô nhập và đoạn văn fill width. Sheet bám cạnh dưới, cao tối đa theo vùng an toàn; list trong sheet cuộn khi cần. Lưới chương/câu dùng ô tối thiểu 48 và gap 8; bản web giảm còn bốn cột dưới 350 px.

Đặt tên layer có nghĩa (`Reader/Verse/01`, `Navigation/Tab/Read`, `Picker/Chapter/Selected`), giữ chữ là text editable và icon là vector. Tạo semantic variable collection Light/Dark từ tokens; bind nền/chữ/trạng thái vào semantic variables. Dùng text styles riêng cho UI, chapter title và reading. Không biến toàn bộ màn hình thành một ảnh nếu cần chỉnh tiếp trong Figma.

Đã tạo [file Figma native của dự án](https://www.figma.com/design/HEP1h675BGTd6rVhVtn4H4) ngày 25/10/2026. Trạng thái, node ID và kết quả kiểm tra cuối được ghi trong `design/figma-handoff.json`. Prototype HTML có tương tác dữ liệu mẫu; các liên kết Figma là click-through giữa những frame dựng sẵn.

## 6. Truy vết yêu cầu

| Yêu cầu | Vị trí thiết kế / bằng chứng cần có |
|---|---|
| FR-01 | F-01 mở thẳng vào đọc, không chặn bằng đăng nhập/quyền |
| FR-02 | Yêu cầu mới bỏ mục nguồn trong F-08; metadata và việc xác minh ấn bản/quyền vẫn được theo dõi nội bộ; không gán dữ liệu giả |
| FR-03 | F-02 sách–chương–câu; F-01 chuyển chương; trạng thái biên |
| FR-04 | F-01/F-06 chính văn rõ số câu; cấu trúc nội dung giữ theo nguồn; thẩm định nội dung riêng |
| FR-05 | F-01 vị trí gần nhất và câu neo sau đổi cỡ chữ; kiểm thử lưu ở bước triển khai |
| FR-06 | Luồng đọc/tìm/lưu/hiển thị hoạt động khi offline trong ứng dụng thật; prototype chỉ mô phỏng bộ mẫu |
| FR-07 | F-03 tham chiếu hợp lệ/sai/mơ hồ, F-02 hỗ trợ chọn thủ công |
| FR-08 | F-03 kết quả có tham chiếu và trích đoạn; trạng thái không dấu |
| FR-09 | F-01 lưu câu, F-04 xem/xóa/mở lại, empty và failure |
| FR-10 | F-05/F-06 chữ và theme; mặc định và trạng thái chữ lớn |
| FR-11 | Should: tô sáng chưa đưa vào mockup lõi, không có CTA tạo kỳ vọng đã hỗ trợ |
| FR-12 | Should: ghi chú chưa đưa vào mockup lõi |
| FR-13 | Should: xuất/nhập chưa đưa vào mockup lõi; thêm khi ghi chú được chọn cùng gói |
| FR-14 | Should: chia sẻ chưa đưa vào mockup lõi khi quyền chưa xác minh |
| FR-15 | F-08 dữ liệu/thông tin; dialog xóa với hủy và hậu quả rõ; phần nguồn được bỏ theo yêu cầu mới |
| FR-16 | State lỗi nội dung và phục hồi; gói hợp lệ/dữ liệu cá nhân không bị xóa qua thao tác thử lại |
| FR-17 | Quy trình chuẩn bị dữ liệu nội bộ; không có màn nhập/chuyển PDF cho người đọc |

## 7. Kiểm chứng prototype

Giao tác vụ, quan sát trước khi hướng dẫn. Dùng đoạn mẫu có trong prototype, không yêu cầu người tham gia chia sẻ ghi chú hoặc lịch sử đọc cá nhân.

1. Từ màn đọc, mở một câu ở chương khác bằng bộ chọn. Ghi số lần quay lại và lỗi chọn.
2. Tìm một địa chỉ có trong mẫu; thử địa chỉ sai và kiểm tra có hiểu cách sửa.
3. Tìm một từ khóa không dấu có trong mẫu; mở kết quả rồi quay lại danh sách.
4. Lưu một câu, vào Đã lưu, mở lại và bỏ lưu. Kiểm tra người dùng tìm được hành động mà không hướng dẫn.
5. Tăng cỡ chữ, bật tối rồi quay lại đọc. Xác nhận câu neo vẫn ở vùng nhìn thấy và nút chính dùng được.
6. Từ trạng thái rỗng, tìm đường vào đọc; mở Góp ý, thử kiểm tra nội dung và giữ bản soạn; thử hủy dialog xóa dữ liệu.

Ghi hoàn thành độc lập, lỗi điều hướng, thời gian và nhận xét. Đặc biệt đánh giá tên tab, khả năng nhận ra bộ chọn địa chỉ và độ thoải mái khi đọc 3–5 phút. Chưa có kết quả kiểm thử; không suy ra usability đạt chỉ từ ảnh mockup.

## 8. Checklist bàn giao

- Tên chính thức và cách viết đúng; tất cả text tiếng Việt hiển thị không lỗi font.
- Frame sáng/tối có cùng thông tin và hành động; component có trạng thái focus/selected/disabled/error.
- Màn 320/360/390 không tràn ngang; chữ lớn và nhãn nhiều dòng không cắt; vùng chạm không chồng lấn.
- Tương phản các cặp token cần được đo trên bố cục thực tế; trình đọc màn hình và safe area được kiểm tra trên ứng dụng thật.
- Link prototype nối đủ các tác vụ chính, có đường quay lại và hủy thao tác; không có CTA chết được trình bày như tính năng đã hoạt động.
- Phân biệt rõ mockup, dữ liệu mẫu và yêu cầu chưa triển khai; FR-11–14 không ngầm trở thành MVP.
- Khi tạo Figma: kiểm tra frame, layer text, auto layout, semantic variables, component variants và quyền truy cập thực tế của file.
