# Yêu cầu sản phẩm BibleApp

Phiên bản 0.5 | 25/10/2026 | Vai trò soạn thảo: Product Owner / Business Analyst

## 1. Trạng thái và cơ sở yêu cầu

**Đã được chủ dự án chấp nhận làm cơ sở thiết kế prototype ngày 25/10/2026.** Những dữ kiện ghi là chưa xác định và điều kiện nghiệm thu nội dung vẫn còn mở; mức ưu tiên và ngưỡng chất lượng cần được đội kỹ thuật ước lượng, kiểm chứng trước khi cam kết phát hành.

| Loại | Nội dung |
|---|---|
| Đã xác nhận — C-01 | Xây dựng một ứng dụng mobile để đọc Bible/Kinh Thánh |
| Đã xác nhận — C-02 | Cần khảo sát và xây dựng yêu cầu theo góc nhìn PO và BA |
| Đã xác nhận — C-03 | Phục vụ người Việt, tập trung đọc và học Kinh Thánh cá nhân |
| Đã xác nhận — C-04 | Ưu tiên bản đầu đọc thuận tiện hằng ngày, kể cả khi không có mạng |
| Đã xác nhận — C-05 | Dùng PDF của chủ dự án tại D:\BB.pdf, chuyển đổi sang text một lần |
| Đã xác nhận — C-06 | Muốn ra mắt sớm; MVP đơn giản, dễ dùng, thu phản hồi trước khi mở rộng |
| Đã xác nhận — C-07 | Tìm kiếm giọng nói, phát nội dung câu và duy trì thói quen là các hướng phát triển sau MVP |
| Đã xác nhận — C-08 | Cần tên ứng dụng dễ tìm trên kho; chọn nền tảng theo chi phí và mức thuận tiện phát hành |
| Đã xác nhận — C-09 | Ngày 24/10/2026, chủ dự án chốt tên chính thức “Ngôi lời: Bible Kinh Thánh” (26 ký tự), giữ cả tiếng Anh và tiếng Việt; thương hiệu ngắn là Ngôi lời, offline được thể hiện trong phụ đề/mô tả |
| Bằng chứng hiện có | Thư mục ban đầu trống. PDF 2.422 trang đã trích toàn bộ thành 4.136.489 ký tự; không trang rỗng hoặc U+FFFD trong bản thô; đã xem trực quan 12 trang mẫu. Chưa hiệu đính toàn bộ hoặc xác minh tên bản dịch/tính đồng nhất của toàn bộ tài liệu |
| Đề xuất — A-01 | Giao diện tiếng Việt; công cụ đọc cá nhân là trung tâm |
| Giả định — A-02 | Nội dung sau chuyển đổi được duyệt và có quyền phân phối kèm ứng dụng, sử dụng offline |
| Giả định — A-03 | Chức năng đọc cơ bản không yêu cầu tài khoản; dữ liệu cá nhân được lưu cục bộ |
| Chưa xác định | Truyền thống/hệ phái phục vụ, tên/phiên bản bản dịch trong PDF, quyền phân phối, nền tảng cuối cùng, thị trường phát hành, ngân sách và mốc ngày cụ thể |

Đã khảo sát chủ dự án qua trao đổi trong chat; chưa có phỏng vấn người dùng cuối hoặc nghiên cứu định lượng. Không dùng bản thảo làm bằng chứng rằng đã chọn một hệ phái, bản dịch hoặc toàn bộ tính năng chi tiết.

## 2. Tầm nhìn và bài toán cần kiểm chứng

Tầm nhìn đề xuất: giúp người đọc mở đúng đoạn Kinh Thánh, đọc thoải mái và tiếp tục việc đọc dù kết nối mạng không ổn định.

Ba giả thuyết cần khảo sát:

1. Người dùng gặp khó khăn khi tìm nhanh một sách–chương–câu trong lúc đọc hoặc tham dự buổi nhóm.
2. Họ cần đọc và tìm kiếm khi không có mạng, với chữ dễ đọc trên điện thoại.
3. Họ muốn quay lại đoạn đã đọc hoặc đã lưu mà không mất thời gian tìm lại.

Điểm khác biệt dự kiến là trải nghiệm tiếng Việt gọn, dễ tiếp cận và đáng tin cậy về nội dung. Chưa có bằng chứng xác nhận đây là khoảng trống thị trường.

### Nhóm người dùng giả định

| Nhóm | Việc cần hoàn thành | Cần kiểm chứng |
|---|---|---|
| Người đọc cá nhân | Mở đọc, tiếp tục đoạn cũ, lưu đoạn quan tâm | Tần suất đọc, thiết bị, nhu cầu offline |
| Người mới đọc | Tìm đúng sách và hiểu cách điều hướng | Tên viết tắt, cách gọi sách, hướng dẫn cần thiết |
| Người lớn tuổi hoặc cần hỗ trợ thị giác | Đọc chữ lớn, thao tác rõ ràng | Cỡ chữ, tương phản, trình đọc màn hình |
| Người học chuyên sâu / người hướng dẫn | Ghi chú, đối chiếu, tra cứu | Có thực sự là đối tượng của bản đầu tiên không |

Không suy diễn hệ phái từ việc người dùng nói tiếng Việt hoặc sử dụng từ “Bible”.

## 3. Khảo sát tài liệu sản phẩm tham khảo

Đây là nghiên cứu qua tài liệu chính thức ngày 24/10/2026, chưa phải thử nghiệm trực tiếp hoặc đánh giá trải nghiệm thực tế.

| Tham khảo | Điều ghi nhận từ nguồn | Hàm ý đề xuất cho BibleApp |
|---|---|---|
| [YouVersion Bible App](https://www.youversion.com/bible-app) | Có đọc/nghe, truy cập offline, dấu trang, tô sáng, ghi chú và so sánh bản dịch | Chọn nhu cầu cốt lõi trước khi mở rộng bộ tính năng |
| [YouVersion: kế hoạch offline](https://help.youversion.com/l/en/article/ihb45ly7lt-access-plans-offline-android) | Kế hoạch đọc và bản Kinh Thánh tải offline có các điều kiện chuẩn bị riêng | “Dùng offline” phải được đặc tả theo từng loại nội dung |
| [Logos Mobile FAQ](https://support.logos.com/hc/en-us/articles/360020441372-Logos-Mobile-FAQ) | Tài nguyên có thể tải để đọc offline; một số công cụ tra cứu và đối chiếu cần mạng | Học chuyên sâu là một hướng sản phẩm có phạm vi lớn hơn đọc cơ bản |
| [API.Bible: licensing](https://care.api.bible/article/369-understanding-api-bible-licensing) | Điều kiện sử dụng phụ thuộc bản dịch, giấy phép và hình thức khai thác | Phải kiểm chứng nguồn và quyền sử dụng trước khi chốt nội dung |

Các hàm ý là phân tích của PO/BA. Chưa chọn API.Bible làm nhà cung cấp; chưa xác nhận bản dịch nào được sử dụng trong dự án.

## 4. Phạm vi sản phẩm đề xuất

### MVP cốt lõi — Must

1. Một bộ nội dung Kinh Thánh trích từ PDF của chủ dự án, được kiểm tra và duyệt, kèm thông tin bản dịch và nguồn.
2. Vào đọc trực tiếp; chọn sách, chương, câu; chuyển chương và tiếp tục vị trí gần nhất.
3. Đọc và tìm kiếm offline bằng bộ nội dung cục bộ hợp lệ.
4. Tìm theo tham chiếu và từ khóa tiếng Việt, hỗ trợ chế độ không dấu.
5. Thêm, xem và xóa dấu trang.
6. Điều chỉnh cỡ chữ; giao diện sáng/tối/theo hệ thống; hỗ trợ tiếp cận cơ bản.
7. Bảo toàn dữ liệu cá nhân khi nâng cấp và bảo vệ nội dung khỏi sửa đổi ngoài quy trình duyệt.

Giả định cơ sở: nội dung lõi đi kèm bộ cài, nên lần mở đầu tiên cũng đọc được khi không có mạng. Nếu không có quyền phân phối theo cách này, cần đổi phương án nội dung và đặc tả lại trải nghiệm tải trước khi phát triển; không coi API truy cập online là đáp ứng offline.

**Công việc chuẩn bị bắt buộc:** chuyển PDF một lần trong quy trình nội bộ thành TXT UTF-8 và dữ liệu có cấu trúc. Ứng dụng đọc dữ liệu đã chuẩn bị; MVP không có chức năng để từng người dùng nhập hoặc chuyển PDF. Chi tiết và tình trạng kiểm chứng nằm ở [tài liệu chuyển đổi](04-chuyen-doi-pdf-mot-lan.md).

### Phần bổ sung — Should, tùy kết quả khảo sát và năng lực

- Tô sáng và ghi chú cá nhân. Ghi chú phải đi cùng chức năng xuất/nhập sao lưu và giải thích cách bảo vệ dữ liệu.
- Sao chép/chia sẻ đoạn đọc qua bảng chia sẻ của hệ điều hành, theo quyền trích dẫn.
- Tải và quản lý thêm gói nội dung nếu nhu cầu nhiều bản dịch được xác nhận.

### Hướng sau MVP — chưa cam kết

- Kế hoạch đọc, đánh dấu hoàn thành và nhắc giờ, theo hướng mở rộng chủ dự án đã nêu.
- Tài khoản, sao lưu đám mây, đồng bộ nhiều thiết bị.
- Tìm kiếm bằng giọng nói và phát nội dung câu, theo hướng chủ dự án đã nêu; cần khảo sát riêng nhận dạng địa chỉ tiếng Việt, quyền micro, quyền audio/TTS và điều kiện offline.
- Nhiều bản dịch, đối chiếu và tài liệu học chuyên sâu.
- Nhóm/hội thánh, bình luận, nội dung cộng đồng; cần thêm vai trò quản trị và kiểm duyệt.
- AI giải thích nội dung; cần khảo sát riêng về nguồn, chất lượng và trách nhiệm biên tập.

Mô hình tài chính chưa được chốt. Chưa đưa quảng cáo, thu phí, quyên góp hoặc mua trong ứng dụng vào phạm vi phát triển.

## 5. Yêu cầu chức năng

M = Must của đề xuất MVP; S = Should, chưa đưa vào cam kết phát hành.

| ID | Mức | Yêu cầu và kết quả mong đợi |
|---|---|---|
| FR-01 | M | Lần mở đầu có thể vào đọc ngay, không cần đăng nhập hoặc cho phép thông báo |
| FR-02 | M | Hiển thị tên, mã, ngôn ngữ, phiên bản nội dung, nguồn, thông tin quyền sử dụng và danh mục sách thực tế của bản dịch |
| FR-03 | M | Chọn sách–chương–câu; chuyển chương trước/sau theo thứ tự của bộ nội dung; đầu/cuối bộ không điều hướng vượt biên |
| FR-04 | M | Hiển thị đúng văn bản và cấu trúc thuộc nguồn đã duyệt: số câu, đoạn, tiêu đề và chú thích nếu nguồn có; phân biệt chú thích với chính văn |
| FR-05 | M | Lưu bản dịch, chương và câu neo gần nhất khi rời màn hình hoặc đưa ứng dụng về nền; mở lại đúng đoạn, kể cả sau khi đổi cỡ chữ |
| FR-06 | M | Đọc, điều hướng, tìm kiếm, lưu dấu trang và đổi hiển thị hoạt động trong chế độ máy bay với nội dung lõi hợp lệ |
| FR-07 | M | Nhận tham chiếu hợp lệ theo tên/biệt danh sách đã duyệt; tham chiếu sai báo rõ, không chuyển sang một câu thay thế |
| FR-08 | M | Tìm từ khóa trong bản dịch hiện tại, theo quy tắc tại mục 6; kết quả có địa chỉ, mã bản dịch và đoạn trích giữ nguyên văn |
| FR-09 | M | Thêm/xóa dấu trang tại một câu; danh sách mở lại đúng câu; lưu lặp cùng tham chiếu không tạo bản sao |
| FR-10 | M | Đổi cỡ chữ, sáng/tối/theo hệ thống; lưu lựa chọn qua các lần mở ứng dụng; không cắt nội dung ở cỡ chữ được hỗ trợ |
| FR-11 | S | Tô sáng một câu hoặc dải câu liên tiếp trong cùng chương; đổi/xóa màu; xem lại trong danh sách cá nhân |
| FR-12 | S | Tạo/sửa/xóa ghi chú tại một câu hoặc dải câu; chỉ báo đã lưu sau khi ghi thành công; ghi chú riêng tư mặc định |
| FR-13 | S | Xuất/nhập dấu trang, tô sáng, ghi chú và cài đặt bằng tệp có phiên bản; xem trước nhập; xử lý bản ghi trùng theo quy tắc tại mục 6 |
| FR-14 | S | Sao chép/chia sẻ chính văn đã chọn kèm địa chỉ, mã bản dịch và ghi nhận nguồn theo giấy phép; không kèm ghi chú riêng tư |
| FR-15 | M | Có trang thông tin nguồn, chính sách dữ liệu và chức năng xóa dữ liệu cá nhân trên máy với xác nhận và mô tả hậu quả |
| FR-16 | M | Khi gói nội dung lỗi hoặc cập nhật không hợp lệ, không kích hoạt gói đó; giữ dữ liệu cá nhân và chỉ dẫn phục hồi |
| FR-17 | M | Chuyển PDF một lần thành TXT và dữ liệu có cấu trúc, có nguồn trang, manifest và báo cáo ngoại lệ; chỉ bộ nội dung đã duyệt mới được đóng gói vào ứng dụng |

Không yêu cầu giao diện quản trị web trong MVP. Người phụ trách nội dung có thể duyệt và phát hành gói theo một quy trình nội bộ được ghi nhận.

## 6. Quy tắc nghiệp vụ

| ID | Quy tắc đề xuất |
|---|---|
| BR-01 | Danh mục, thứ tự sách, số chương/câu và cách đánh số đi theo từng bản nội dung. Không cố định một danh mục cho mọi truyền thống hoặc bản dịch |
| BR-02 | Tham chiếu lưu phải gắn với bản dịch, hệ tham chiếu, mã sách ổn định và câu/dải câu; kèm phiên bản gói để truy vết. Không dùng vị trí trong danh sách làm định danh |
| BR-03 | Cùng tên sách–chương–câu giữa hai bản dịch chưa đủ để xác nhận cùng đoạn. Chỉ đối chiếu khi có ánh xạ đã duyệt; trường hợp thiếu/gộp/tách câu phải được biểu diễn rõ |
| BR-04 | Chính văn giữ nguyên nguồn đã duyệt. Chuẩn hóa Unicode và bỏ dấu chỉ áp dụng cho chỉ mục tìm kiếm; không thay đổi văn bản hiển thị |
| BR-05 | Tìm từ khóa không phân biệt hoa/thường; chuẩn hóa Unicode NFC; mặc định hỗ trợ không dấu, gồm đ→d. Tách theo khoảng trắng; mỗi kết quả là một câu chứa đủ các từ khóa như các từ hoàn chỉnh, không bắt buộc đúng thứ tự. Không tìm ngữ nghĩa hoặc gộp từ qua hai câu trong MVP |
| BR-06 | Kết quả tìm theo thứ tự sách–chương–câu của bản dịch. Tên sách viết tắt/không dấu được lấy từ danh mục đã duyệt; biệt danh mơ hồ yêu cầu chọn sách. Bộ ví dụ có/không dấu là cơ sở nghiệm thu |
| BR-07 | “Sẵn sàng offline” chỉ áp dụng khi dữ liệu đủ theo manifest, toàn vẹn, có quyền sử dụng và đọc thử thành công. Đã từng mở online không đồng nghĩa đã có gói offline |
| BR-08 | Cập nhật gói chỉ được thay thế gói đang dùng sau khi kiểm tra thành công. Nếu thay đổi tham chiếu mà không ánh xạ được, giữ mục cá nhân và đánh dấu cần xử lý; không tự gắn sang câu khác |
| BR-09 | Dữ liệu cá nhân lưu cục bộ; không có hứa hẹn tự khôi phục khi đổi máy. Quyết định rõ sao lưu hệ điều hành trước khi tuyên bố dữ liệu chỉ nằm trên thiết bị |
| BR-10 | Nếu có xuất/nhập: giữ UUID của bản ghi; cùng UUID và cùng dữ liệu thì bỏ qua bản sao; khác dữ liệu thì giữ cả hai với bản nhập là bản xung đột có UUID mới. Nhập không xóa hoặc ghi đè dữ liệu hiện có; kiểm tra hoàn tất trước khi ghi |
| BR-11 | Tệp sao lưu mặc định không chứa toàn văn Kinh Thánh; chỉ có dữ liệu cá nhân và tham chiếu. Mục chưa có bản dịch tương ứng được giữ và báo cần nội dung; không tự chuyển bản dịch |
| BR-12 | Không ghi chính văn, nội dung ghi chú, từ tìm kiếm hoặc tham chiếu đang đọc vào log/analytics mặc định. Báo lỗi nội dung chỉ gửi khi người dùng chủ động xem và gửi thông tin |
| BR-13 | Mở một chương không đồng nghĩa đã đọc xong. Nếu có kế hoạch đọc ở giai đoạn sau, người dùng đánh dấu hoàn thành theo quy tắc được khảo sát riêng |

## 7. Luồng chính và màn hình

| Luồng | Diễn biến chính | Ngoại lệ cần xử lý |
|---|---|---|
| UF-01 — Đọc lần đầu | Mở ứng dụng → vào bản nội dung lõi → chọn sách/chương → đọc | Gói lỗi: báo rõ và hướng dẫn phục hồi, không hiện chính văn thiếu như bản đầy đủ |
| UF-02 — Tiếp tục đọc | Mở lại → về câu neo gần nhất → tiếp tục | Câu neo không còn hợp lệ: giữ tham chiếu cũ và cho chọn vị trí; không âm thầm bỏ qua |
| UF-03 — Tìm đoạn | Nhập địa chỉ hoặc từ khóa → chọn kết quả → mở đúng câu → quay lại danh sách giữ truy vấn/vị trí | Địa chỉ sai, biệt danh mơ hồ, không có kết quả, chỉ mục chưa sẵn sàng |
| UF-04 — Lưu dấu trang | Chọn câu → thêm dấu trang → mở mục Đã lưu → chọn → về câu | Lưu thất bại phải báo lỗi; không hiển thị thành công giả |
| UF-05 — Ghi chú, tùy chọn | Chọn đoạn → viết → lưu → xem/sửa trong mục cá nhân → xuất sao lưu | Thiếu dung lượng, tệp hỏng, xung đột nhập, bản dịch chưa có |

Cấu trúc màn hình đề xuất: **Đọc**, **Tìm kiếm**, **Đã lưu**, **Cài đặt/Thông tin**. Bộ chọn sách–chương–câu nằm trong màn hình Đọc. Không thêm màn hình trang chủ riêng nếu chưa có nhu cầu rõ ràng.

Đọc là màn hình mặc định; nội dung chính chiếm ưu tiên. Prototype cần kiểm chứng điều hướng một tay, trở về đoạn cũ và chữ lớn trước khi thiết kế chi tiết.

## 8. Dữ liệu cần quản lý

| Đối tượng | Thuộc tính nghiệp vụ chính |
|---|---|
| BibleEdition | Mã bản dịch, tên, ngôn ngữ, danh mục sách, hệ tham chiếu, nguồn, chủ thể quyền và điều kiện sử dụng |
| ContentPackage | Bản dịch, phiên bản gói, manifest, kiểm tra toàn vẹn, phiên bản ứng dụng tương thích, trạng thái duyệt |
| Book / Chapter / Verse | Mã ổn định, thứ tự hiển thị, nhãn chương/câu từ nguồn, chính văn và cấu trúc liên quan |
| PersonalItem | UUID, loại mục, tham chiếu bản dịch, câu đầu/cuối, màu/nội dung nếu có, thời điểm tạo/sửa |
| ReadingPosition | Bản dịch, câu neo, phiên bản nội dung, thời điểm lưu |
| ReaderSettings | Cỡ chữ, chủ đề, tùy chọn tìm kiếm và tùy chọn tiếp cận |

Đây là mô hình nghiệp vụ, chưa phải quyết định về cơ sở dữ liệu hoặc framework. Với một gói đóng sẵn và dữ liệu cục bộ, luồng đọc không cần phụ thuộc máy chủ; hạ tầng đồng bộ chỉ xem xét khi có nhu cầu được xác nhận.

## 9. Yêu cầu phi chức năng

Tất cả ngưỡng dưới đây là mục tiêu đề xuất cần thống nhất với đội kỹ thuật. Chọn ít nhất một Android cấu hình phổ thông và một iPhone nếu cả hai nền tảng nằm trong phạm vi; ghi cụ thể mẫu máy, OS, bản build và phiên bản gói. Chưa chốt phiên bản OS tối thiểu.

| ID | Mục tiêu | Cách nghiệm thu |
|---|---|---|
| NFR-01 | Mở từ trạng thái ứng dụng đã tắt đến khi đọc được: p95 ≤ 2 giây | 30 lượt trên mỗi thiết bị chuẩn, build phát hành, offline với gói lõi; tách thời gian cài đặt khỏi thời gian mở |
| NFR-02 | Chuyển chương p95 ≤ 500 ms; tìm kiếm p95 ≤ 1 giây | 30 lượt/tác vụ/thiết bị; đủ bộ nội dung lõi và 1.000 dấu trang; công bố tập truy vấn |
| NFR-03 | 100% đơn vị nội dung khớp nguồn chuẩn sau các phép chuyển đổi được duyệt | So sánh tự động toàn bộ gói; duyệt mẫu bố cục, thơ, chú thích và các trường hợp đặc biệt; không tự coi mọi bản dịch có cùng tổng số câu |
| NFR-04 | Không mất dữ liệu đã báo lưu thành công trong bộ thử vòng đời ứng dụng | Lưu → đưa về nền → đóng cưỡng bức → mở lại → nâng cấp; kiểm tra dấu trang và ghi chú nếu được đưa vào scope |
| NFR-05 | Nội dung và tác vụ chính dùng được ở cỡ chữ hệ thống 200%, với trình đọc màn hình | Kiểm tra không che/cắt chữ, nhãn điều khiển, thứ tự focus, thông báo lỗi và thông tin không chỉ phụ thuộc màu |
| NFR-06 | Đọc cơ bản không cần quyền danh bạ, vị trí hoặc micro; không có dữ liệu đọc/ghi chú trong log mặc định | Rà soát quyền, log và lưu lượng mạng của bản phát hành; chốt riêng cấu hình sao lưu hệ điều hành |
| NFR-07 | Gói hỏng hoặc cập nhật thất bại không phá gói hợp lệ và dữ liệu cá nhân hiện có | Thử gói thiếu, sai phiên bản, mất dung lượng, dừng giữa cập nhật; kiểm tra tính toàn vẹn trước kích hoạt |
| NFR-08 | Dữ liệu cá nhân nằm trong vùng lưu riêng của ứng dụng; xóa dữ liệu không xóa chính văn; chính sách sao lưu minh bạch | Kiểm tra lưu trữ và cấu hình backup. Nếu có tệp xuất, thông báo tệp chứa dữ liệu riêng tư trước khi lưu/chia sẻ |

Không đưa tỷ lệ crash, kích thước bộ cài hoặc mức RAM thành cam kết khi chưa có prototype và thiết bị chuẩn; bổ sung sau phép đo đầu tiên.

## 10. Mục tiêu pilot và cách đo

Mục tiêu học hỏi đề xuất cho nhóm 10 người thuộc đối tượng đã chọn:

- Ít nhất 8/10 người tự mở được đoạn được giao, tìm đoạn và mở lại dấu trang mà không cần hướng dẫn trực tiếp.
- Ít nhất 9/10 người mở và tìm được nội dung khi chế độ máy bay bật.
- Sau bảy ngày, khảo sát số ngày sử dụng, lý do quay lại/bỏ dùng và vấn đề gây cản trở; chưa áp đặt chỉ tiêu retention khi chưa có đường cơ sở.

Đo bằng quan sát có sự đồng ý và phiếu tác vụ; không cần hệ thống analytics trong MVP. Chỉ dùng đoạn đọc thử đã thống nhất, không thu lịch sử đọc hoặc nội dung ghi chú cá nhân. Mẫu pilot giúp phát hiện vấn đề, không đại diện cho toàn thị trường.

## 11. Rủi ro, phụ thuộc và điều kiện chốt

| ID | Rủi ro / điều chưa rõ | Việc cần làm | Người quyết định đề xuất |
|---|---|---|---|
| R-01 | Chưa có quyền phân phối offline, tìm kiếm hoặc trích dẫn | Lưu nguồn, phiên bản và bằng chứng quyền cho từng cách dùng; xác minh riêng audio/TTS nếu mở rộng | Chủ dự án + đầu mối nội dung |
| R-02 | Chưa rõ danh mục sách, cách gọi sách và bản dịch phù hợp | Chọn nhóm người dùng; mời người có chuyên môn của nhóm đó duyệt | Chủ dự án + người duyệt nội dung |
| R-03 | Sai hoặc mất cấu trúc chính văn khi nhập dữ liệu | Xây bộ kiểm tra nội dung và quy trình duyệt trước phát hành | Nội dung + kỹ thuật + QA |
| R-04 | Phạm vi mở rộng vượt ngân sách | Chốt một mục tiêu chính; tách Must/Should; ghi chi phí thay đổi trước khi bổ sung | Chủ dự án/PO |
| R-05 | Mất dữ liệu khi đổi máy hoặc gỡ ứng dụng | Mô tả giới hạn lưu cục bộ; nếu có ghi chú, đưa xuất/nhập vào cùng gói tính năng | PO + kỹ thuật |
| R-06 | Thiếu người vận hành và sửa lỗi nội dung | Chỉ định đầu mối nhận lỗi, biên tập, duyệt gói và phát hành sửa lỗi | Chủ dự án |

Chưa ước lượng ngân sách hoặc cam kết ngày ra mắt. Đối tượng và ưu tiên offline đã xác nhận; cần chốt nền tảng, nội dung hợp lệ, Must cuối cùng và năng lực đội ngũ trước khi ước lượng. Đề xuất Android trước theo phân tích [nền tảng và lộ trình](06-nen-tang-va-lo-trinh.md); đây chưa phải quyết định phát hành của chủ dự án.

Trước phát triển: hoàn thành các quyết định D-01 đến D-06 trong tài liệu khảo sát; thẩm định prototype cho luồng đọc/tìm; xác nhận bộ nội dung mẫu. Trước phát hành: áp dụng checklist trong product backlog.
