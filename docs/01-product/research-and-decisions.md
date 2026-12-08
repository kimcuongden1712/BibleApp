# Nghiên cứu và quyết định sản phẩm

Baseline liên quan: **NL-REQ-1.1, 25/10/2026**. Tài liệu này là nguồn chuẩn cho bằng chứng chủ dự án, giả định nghiên cứu và quyết định sản phẩm. Định nghĩa yêu cầu ở [đặc tả sản phẩm](product-specification.md); tiêu chí nghiệm thu ở [backlog](../02-requirements/backlog.md); quy trình thay đổi ở [governance](../00-governance/change-control.md).

## 1. Phạm vi bằng chứng

Bằng chứng hiện có gồm trao đổi trực tiếp với chủ dự án trong phiên làm việc, tài liệu và prototype trong workspace, các báo cáo kiểm tra được lưu cùng checksum. Chưa có dữ liệu phỏng vấn người dùng cuối, quan sát pilot, số liệu retention, thử nghiệm ASO hoặc khảo sát định lượng. Không biến câu hỏi phỏng vấn hoặc một đề xuất của AI thành kết quả nghiên cứu.

Các trích đoạn ngắn dưới đây lấy từ câu trả lời/chỉ dẫn của chủ dự án có thể đọc trong ngữ cảnh phiên làm việc. Không có bản xuất hội thoại độc lập kèm timestamp/message ID cho từng câu. Ngày 24–25/10/2026 của các quyết định cũ là ngày được ghi trong tài liệu dự án; không giả là timestamp độc lập của từng tin nhắn. Xác nhận baseline cuối và phạm vi ủy quyền được lưu tại [baseline](../00-governance/baseline.md). Không lưu mật khẩu PDF, khóa, token hoặc thông tin cá nhân không cần thiết.

## 2. Dữ kiện từ chủ dự án

Giữ ID C-01–09 từ bộ yêu cầu trước. Những hàng này là bằng chứng nhu cầu/quyết định của chủ dự án, không phải kết quả đại diện cho mọi người dùng.

| ID | Dữ kiện và nguồn | Trạng thái |
|---|---|---|
| C-01 | Yêu cầu xây dựng ứng dụng mobile đọc Bible/Kinh Thánh; chỉ dẫn hiện tại xác định ứng dụng Android | Đã xác nhận; D-16 làm rõ nền tảng |
| C-02 | Yêu cầu khảo sát/xây dựng yêu cầu dưới vai trò PO/BA và sau đó thiết kế prototype | Đã thực hiện tài liệu/prototype; chưa phải nghiên cứu người dùng cuối |
| C-03 | Câu trả lời: “Người Việt, tập trung đọc và học Kinh Thánh cá nhân” | Nhóm mục tiêu đã xác nhận |
| C-04 | Câu trả lời: “Đọc thuận tiện hằng ngày, kể cả khi không có mạng” | Ưu tiên sản phẩm đã xác nhận |
| C-05 | Chủ dự án cung cấp một PDF và yêu cầu chuyển sang text một lần | Đầu vào/công việc nội bộ đã xác nhận; quyền và chính văn còn phải duyệt |
| C-06 | Muốn ra sớm, MVP đơn giản/dễ dùng, xem phản hồi rồi phát triển tiếp | Đã xác nhận định hướng; không phải cam kết ngày hoặc ngân sách |
| C-07 | Muốn tìm bằng giọng nói, phát nội dung câu và hỗ trợ thói quen trong tương lai | Hướng sau MVP; chưa cam kết phạm vi chi tiết |
| C-08 | Muốn tên dễ tìm trên kho và nền tảng phát hành rẻ/thuận tiện | Đã xác nhận tiêu chí; không chứng minh xếp hạng ASO hoặc thời gian duyệt |
| C-09 | Xác nhận dùng tên “Ngôi lời: Bible Kinh Thánh” | Tên chính thức đã chốt; chưa chứng minh đã đăng ký/khả dụng trên kho |

Các chỉ dẫn mới sau C-09 được ghi bằng D-14–17, không đổi số C cũ: bỏ mục nguồn trong Cài đặt và dòng metadata khi chọn câu, thêm Góp ý và câu ngẫu nhiên ở footer, xác định Android, chốt final requirements/baseline và yêu cầu chuẩn bị handover trước coding.

## 3. Giả định và câu hỏi chưa được nghiên cứu xác nhận

| ID giữ từ tài liệu cũ | Nội dung | Trạng thái trong baseline |
|---|---|---|
| A-01 | Giao diện tiếng Việt, công cụ đọc cá nhân là trung tâm | Đã trở thành định hướng thiết kế được chốt; mức dễ dùng cần kiểm chứng người dùng |
| A-02 | Chính văn sau chuyển đổi được duyệt và có quyền đi kèm bộ cài, dùng offline | Điều kiện khả thi còn mở; không được coi là đã có giấy phép |
| A-03 | Đọc cơ bản không cần tài khoản; dữ liệu cá nhân cốt lõi lưu cục bộ | Được chọn trong baseline; chi tiết OS backup chưa chốt, góp ý là luồng gửi chủ động riêng |

Những vấn đề cần kiểm chứng: người đọc tìm đoạn bằng địa chỉ hay vài từ; cách gọi/tên viết tắt họ quen; tần suất và bối cảnh offline; thiết bị/cỡ chữ dùng thực tế; khả năng tự phát hiện bộ chọn và Lưu câu; giới hạn dấu trang có đủ cho bản đầu; người dùng có hiểu góp ý gửi ra ngoài trong khi đọc vẫn offline; có nhớ/gõ đúng tên ứng dụng hay không. Chưa có bằng chứng xác nhận khoảng trống thị trường hoặc việc thêm “Bible” vào tên làm tăng lượt cài.

## 4. Kế hoạch nghiên cứu còn cần thực hiện

| Hoạt động | Cách làm đề xuất | Đầu ra cần lưu |
|---|---|---|
| Làm rõ vận hành/nội dung | Chủ dự án, đầu mối nội dung và kỹ thuật chốt ấn bản/quyền/người duyệt, thiết bị, backup, nhận góp ý và vận hành | Quyết định có nguồn/ngày, tác động và trách nhiệm |
| Phỏng vấn vấn đề | 6–8 người đúng nhóm mục tiêu, 25–30 phút; hỏi tình huống gần nhất trước khi giới thiệu tính năng | Hành vi, bối cảnh, trở ngại, mức ảnh hưởng; trích dẫn thật đã được phép ghi |
| Thử prototype | 5 người; giao tác vụ mở đoạn/tìm/lưu/chỉnh chữ/góp ý; quan sát trước khi hướng dẫn | Hoàn thành độc lập, thời gian, lỗi và đề xuất thay đổi có bằng chứng |
| Rà soát chính văn/quyền | Người có trách nhiệm đối chiếu dữ liệu với PDF và quyền sử dụng | Phiên bản/checksum được duyệt, nhật ký sửa và ngoại lệ |
| Pilot Android | 10 người, bảy ngày sau khi có bản chạy an toàn và nội dung hợp lệ | Kết quả tác vụ/offline, lý do quay lại/bỏ dùng và quyết định ưu tiên tiếp theo |

Số người và thời lượng là thiết kế nghiên cứu kế thừa, chưa có lịch tuyển hoặc kết quả. Mục tiêu pilot ở [đặc tả sản phẩm](product-specification.md) là ngưỡng học hỏi, không phải dữ liệu đã đạt. Không cần liên hệ hay gửi lời mời ngoài phạm vi được giao. Không thu lịch sử đọc, ghi chú riêng hoặc niềm tin cá nhân để hoàn thành tác vụ thử.

### Bộ câu hỏi phỏng vấn

1. Lần gần nhất bạn đọc Kinh Thánh trên điện thoại là khi nào, đang làm gì và gặp trở ngại gì?
2. Khi mở app, tác vụ đầu tiên thường là đọc tiếp, chọn địa chỉ hay tìm từ nhớ được?
3. Bạn gọi/tìm tên sách thế nào? Có gõ không dấu hoặc dùng tên viết tắt không?
4. Khi nào bạn cần đọc mà không có mạng? Có cần đọc ngay sau cài đặt không?
5. Dấu trang có đủ cho cách đọc hiện tại? Nếu cần ghi chú, bạn muốn tìm lại/sao lưu thế nào, không cần chia sẻ nội dung riêng?
6. Thiết bị, cỡ chữ và hỗ trợ tiếp cận nào ảnh hưởng việc đọc? Hãy thao tác trên đoạn mẫu nếu đồng ý.
7. Bạn hiểu dữ liệu nào nằm trên máy và điều gì xảy ra khi đổi/gỡ app?
8. Khi gửi góp ý, bạn muốn nhận phản hồi ra sao? Có sẵn sàng để lại email tùy chọn không?
9. Điều gì khiến bạn quay lại dùng hoặc bỏ ứng dụng sau một tuần?

Trước ghi chép/quan sát phải xin sự đồng ý thích hợp. Mẫu ghi nhận: mã người tham gia → bối cảnh → hành vi quan sát → trở ngại → cách xử lý hiện tại → mức ảnh hưởng → giả thuyết yêu cầu → mức tin cậy. Không dựng câu trả lời hoặc trích dẫn giả. Mọi kết quả mới đi vào [sổ phản hồi/thay đổi](../07-feedback/feedback-and-changes.md), rồi liên kết tới quyết định/yêu cầu bị tác động.

## 5. Decision register

Các quyết định sản phẩm không bị đổi thành ADR kỹ thuật. Giữ D-01–13 và bổ sung D-14–17. Baseline NL-REQ-1.0 chốt yêu cầu; phần chưa có bằng chứng triển khai, giấy phép hoặc vận hành vẫn được ghi rõ. Dòng mới có thể làm rõ hoặc thay phần lựa chọn cũ, nhưng lịch sử đề xuất được giữ trong bản gốc đã lưu tại `docs/history/pre-baseline-1.0/files/`.

| ID | Quyết định và lý do | Trạng thái, nguồn và lịch sử | Tác động |
|---|---|---|---|
| D-01 | Phục vụ người Việt đọc/học cá nhân; không tự chọn hệ phái | Chủ dự án xác nhận C-03; truyền thống nội dung còn cần đầu mối xác nhận | GOAL-001, nội dung/thuật ngữ |
| D-02 | Ưu tiên đọc hằng ngày offline, MVP đơn giản | C-04/C-06; các tác vụ chi tiết từng là đề xuất, nay thuộc D-17 | FR-01, FR-03–10, thứ tự MVP |
| D-03 | Dùng PDF chủ dự án làm đầu vào; chỉ đóng gói bản có quyền và được duyệt | C-05 xác nhận nguồn; ấn bản, quyền phân phối và người duyệt chưa có bằng chứng hoàn tất | FR-02, FR-04, FR-16–17, điều kiện phát hành |
| D-04 | Nền tảng được cân nhắc theo chi phí và thuận tiện | Trước đây Android là khuyến nghị; D-16 thay phần nền tảng chưa chốt; framework/OS/thiết bị còn mở | Kiến trúc, test, phát hành |
| D-05 | Không đặt ngân sách/mốc ngày giả định khi chưa có năng lực và phụ thuộc | Chưa có số ngân sách, đội ngũ hoặc ngày ra mắt được xác nhận; mong muốn ra sớm theo C-06 | Ước lượng và kế hoạch thực hiện |
| D-06 | Không tài khoản, dữ liệu đọc cốt lõi cục bộ; Should ngoài MVP; ghi chú nếu chọn phải đi cùng xuất/nhập | Ban đầu là phương án; được D-17 chốt trong phạm vi. OS backup còn mở | FR-01, FR-09, FR-11–15, BR-09–11 |
| D-07 | Tìm theo từ hoàn chỉnh, không dấu/đ→d; biệt danh mơ hồ phải chọn | Quy tắc được chốt ở D-17; danh mục biệt danh và tập truy vấn đầy đủ cần người nội dung duyệt | FR-07–08, BR-04–06, AC-02.4/AC-05.* |
| D-08 | Chưa đưa mô hình tài chính vào MVP; thị trường/chủ thể phát hành chưa chốt | Không có xác nhận thu phí/quảng cáo/quyên góp hoặc thị trường phát hành | Phạm vi, quyền nội dung và store metadata |
| D-09 | Phải có đầu mối hỗ trợ, sửa chính văn và phát hành | Chưa chỉ định cá nhân/vai trò vận hành cụ thể; mở rộng nhu cầu ở D-15 | FR-18, R-06 và điều kiện vận hành |
| D-10 | Đo bằng tác vụ/quan sát có đồng ý, không thu lịch sử/ghi chú mặc định | Mục tiêu pilot kế thừa; chưa có người tham gia hoặc kết quả | GOAL-003, NFR-06, nghiên cứu |
| D-11 | Tên chính thức **Ngôi lời: Bible Kinh Thánh**, không thêm Offline vào tên | Chủ dự án chốt tên; tài liệu cũ ghi 24/10/2026. Metadata là bản mẫu, tên trên kho/nhãn hiệu chưa xác minh | Tên app, tài liệu, listing; không ngầm hỗ trợ tiếng Anh |
| D-12 | Tách trích xuất PDF khỏi nghiệm thu chính văn | Báo cáo đã có: 2.422 trang, 66 sách/1.189 chương, 40 chương cần soát ứng viên; chưa hiệu đính toàn bộ. Prototype dùng bốn chương/113 câu mẫu | FR-04/17, quản lý phiên bản gói và duyệt nội dung |
| D-13 | Chuyển từ yêu cầu sang prototype để review | Chủ dự án nói requirements phù hợp rồi yêu cầu mockup; tài liệu ghi 25/10/2026. Đây là chấp nhận cơ sở thiết kế, không phải release approval | UX, prototype HTML/Figma; được làm rõ thêm bởi D-17 |
| D-14 | Bỏ mục Nguồn Kinh Thánh trong Cài đặt và bỏ dòng metadata/trạng thái trong hộp câu đã chọn | Yêu cầu trực tiếp của chủ dự án sau UX review; baseline hiện hành giữ metadata gói và nghĩa vụ theo giấy phép, không tạo trang nguồn thay thế | FR-02, FR-15, AC-01.2, F-08 và hộp câu |
| D-15 | Thêm Góp ý và câu Kinh Thánh ngẫu nhiên ở footer | Chủ dự án yêu cầu chức năng chung. Chi tiết ba loại, 10–2.000 ký tự, email tùy chọn, bản soạn trong phiên và random một lần/phiên do thiết kế 0.3 đề xuất, được kế thừa vào D-17. Gửi thật chưa có nơi nhận/API | FR-18–19, US-12–13, F-08/F-09; dịch vụ, privacy và kiểm thử mới |
| D-16 | Android là nền tảng MVP hiện tại | Chỉ dẫn consolidation hiện tại mô tả ứng dụng Android; chốt trong D-17. Không suy ra lựa chọn Kotlin/Flutter/React Native hoặc OS tối thiểu | Thay trạng thái Android đề xuất ở D-04; iOS ngoài MVP |
| D-17 | Chốt final requirements thành **NL-REQ-1.0**, hợp nhất tài liệu và chuẩn bị handover trước coding | Chủ dự án xác nhận nội dung yêu cầu đã chốt final và yêu cầu baseline/handover hoàn chỉnh ngày 25/10/2026. Cho phép consolidation tài liệu; không tuyên bố ứng dụng đã xong hoặc release được duyệt | Toàn bộ FR/NFR/BR và AC; thay trạng thái chỉ-draft của yêu cầu, giữ các phụ thuộc kỹ thuật/pháp lý còn mở |
| D-18 | Sửa APK theo phản hồi cài thiết bị thật: nhãn cài/launcher, copy Về Ngôi lời, footer khi vào Cài đặt, chạm câu/helper, highlight vàng/đậm và bỏ nút xóa; đánh giá UX picker | Yêu cầu PO26/10/2026, gồm tin bổ sung bỏ nút xóa. Các sửa được yêu cầu trực tiếp; picker mở chương hiện tại là khuyến nghị UX được coding agent triển khai trong phạm vi giao, không giả thành kết quả nghiên cứu hay lựa chọn chi tiết PO đã duyệt. Giải pháp Góp ý chưa chọn dịch vụ. Sửa spacing có ledger không duyệt toàn văn/quyền | NL-REQ-1.1; CHG-005; FR-08/09/15/19, UX, native, content/tests |
| D-19 | Góp ý gửi trong app tới **anhtt.coder@gmail.com**; form hiện tại giữ nguyên, PO tự tổng hợp mail | PO cung cấp địa chỉ và xác nhận chưa có hosting/API/email service ngày26/10. Apps Script là lựa chọn kỹ thuật chuẩn bị theo ADR-006; chưa có OAuth/deployment URL/live delivery. Không xem việc cung cấp email là chứng nhận thư đã gửi hoặc đã vào Inbox | FR-18; US-12; CHG-006; giữ63AC và baselineNL-REQ-1.1 |

| D-20 | Rà toàn corpus, tóm tắt/tiêu đề/ghi chú mục in đậm đúng vị trí; số câu tăng1sp và đậm; dropdown vào tìm sách “Chọn đoạn”; icon có chữ Bible | Yêu cầu trực tiếp PO26/10/2026, ví dụ Dân số ký1. Thay lựa chọn entry vào Chương ở D-18; không đổi nội dung câu, không tự hiệu đính lời văn. PO đã yêu cầu chưa build APK mới. Có nguồn font2422trang, không phải nghiên cứu người dùng hoặc duyệt toàn văn | CHG-007; AC-01.3/01.6/02.5/07.1; UX F-01/02; nguồn hiện tại chưa build/test thiết bị |

| D-21 | Giữ cố định version phát triển đến lần publish Google Play thành công; bắt đầu version store theo mức khởi đầu hợp lệ | PO26/10/2026 yêu cầu không tăng version theo task. Quy ước triển khai: debug0.1.0-dev/code5 giữ cài đè; store1.0.0/code1 nếu Console chưa dùng. Google không đặt versionName thấp nhất; mọi artifact mới upload phải tuân mã tăng/chưa dùng. Không upload/build trong task | CHG-008; chính sách versioning; app Gradle; không sửa FR/US/AC hoặc hồi tố evidence cũ |

| D-22 | Thanh chương ở giữa; picker ba bước; phục hồi X và gợi ý tìm kiếm; layout Aa theo prototype | PO26/10/2026 bổ sung trong lúc build APK. Thay yêu cầu bỏ clear của D-18; gợi ý cố định lấy đúng prototype, không là đề xuất AI hoặc lịch sử tìm kiếm. Cho phép build mới đã được PO đưa ra trước tin này, tiếp tục cho bản chứa delta | CHG-009; FR-08; AC-02.2/02.5/05.5/07.1; F-01/02/03/06; source và native tests |

| D-23 | Duyệt66mã và hiển thị cùng tên; lịch sử local đúng3mục; giữ AND matching, ưu tiên cụm liền nhau | PO duyệt danh sách từ lượt trước, yêu cầu mọi chỗ hiển thị tên kèm mã, lưu Enter/check, đồng ý quy tắc lịch sử kể cả mở kết quả/chọn lại. Quyết định cuối giữ matching hiện tại, không chuyển thành lọc exact phrase. Lệnh chưa build ở lượt trước vẫn áp dụng | CHG-010; FR-03/07/08; BR-05; AC-02.4/05.3/05.4/05.5; nguồn mới chưa build |

| D-24 | Email góp ý bắt buộc; xử lý lỗi gửi; helper theo prototype hiện có | PO báo đủ form vẫn lỗi và yêu cầu email bắt buộc, helper giống prototype. Inspect nguồn cho thấy copy helper trùng nhưng native thiếu khung/icon/X/persist; trích nguồn/hash giữ trong report. GET kiểm lại trả missing doGet, không POST/email thử. Không xác nhận deployment/Inbox | CHG-011; FR-18; AC-12.1/12.2/12.4/06.4; F-01/09; source chưa build |

| D-25 | Giao diện sáng theo màu prototype | PO yêu cầu bổ sung sau D-24. CSS hiện có xác định nền/chữ/xanh/soft/line; palette cơ bản Android đã khớp nhưng component/default surface cần gắn màu rõ. Chỉ đổi light branch, giữ vàng/đậm tìm kiếm theo FR-08; không tự đổi dark | CHG-012; UX F-01–09; AC-07.1; source chưa build, static audit không thay native QA |

## 6. Cơ sở nghiên cứu thị trường và nền tảng

Tài liệu ban đầu có tham khảo công khai YouVersion, Logos, API.Bible và hướng dẫn Google/Apple về listing, phí và phát hành, ghi ngày 24/10/2026. Những ghi nhận đó là desk research từ nguồn chính thức, không phải thử sản phẩm với người dùng; API.Bible chưa được chọn làm nhà cung cấp. Không tái xác nhận mức phí/quy định hiện hành trong lần hợp nhất này. Khi chuẩn bị nộp kho phải kiểm tra lại nguồn chính thức theo [lộ trình phát hành](../05-delivery/platform-and-roadmap.md).

Tên song ngữ phù hợp lựa chọn nhận diện của chủ dự án. Chưa có thử nghiệm chứng minh tên tăng thứ hạng hoặc lượt cài, chưa kiểm tra đầy đủ nhãn hiệu và chưa đặt chỗ tên. Metadata dự kiến mô tả đọc offline, chọn địa chỉ, tìm câu, đọc tiếp, chỉnh hiển thị và dấu trang; chỉ được sử dụng khi bản phát hành thật đáp ứng. Không quảng bá giọng nói/audio/kế hoạch đọc trước khi có tính năng.

## 7. Phần còn phải làm rõ khi triển khai

Tại lúc chốt yêu cầu, các nhóm framework/OS và OS backup ở D-04/D-06 chưa chọn. Phase coding ngày 26/10 đã giải quyết bằng ADR-001/002; chủ dự án tiếp tục yêu cầu dùng toàn bộ dữ liệu PDF, được ghi tại ADR-004 và CHG-004. Đây là cập nhật triển khai, không ghi ngược thành quyết định PO lịch sử. Xem [hiện trạng kỹ thuật](../04-architecture/technical-specification.md).

Còn mở: ấn bản/quyền/người duyệt; tách tiêu đề/chú thích/hiệu đính toàn corpus; danh mục biệt danh/tập truy vấn và thiết bị chuẩn; nơi nhận/API, retention và người xử lý góp ý; chủ thể/thị trường phát hành; ngân sách, năng lực và mốc ra mắt. Các phụ thuộc không làm mất trạng thái final của NL-REQ-1.0. Quyết định kỹ thuật cần ADR; thay đổi phạm vi theo governance. Không lấp mục mở bằng đề xuất AI chưa được quyết định.

## Quyết định chuẩn bị phát hành ghi nhận29/10/2026

| ID | Quyết định và lý do | Trạng thái, nguồn | Tác động |
|---|---|---|---|
| D-26 | Dev7Jobs là developer display name, mục tiêu18+, thị trườngViệtNam; email hỗ trợ/privacy công khai anhtt.coder@gmail.com | PO xác nhận trực tiếp; báo đã thanh toán và Google đang xác minh identity/phone; accounttype/legalidentity chưa xác nhận. Cho phép chuẩn bị policy/listing/release, chưa cho phép publish | CHG-013; hồ sơ release1.0.0; không tự đổi nguồn PDF/giấy phép hoặc IARC |
| D-27 | Bỏ form và gửi góp ý trong app, chỉ hiển thị nguyên văn câu liên hệ email do PO cung cấp | PO trả lời trong task29/10: không bắt nhập email/nội dung/bất cứ gì; thay D-19/D-24 về form. Không phê duyệt thời hạn giữ12tháng/phản hồi30ngày đã đề xuất trước | CHG-013; FR-18; BR-09/12; US-12 và AC-12.1–12.6; F-09/UF-06; bỏ endpoint/runtime/INTERNET; không tự tắt dịch vụGoogle bên ngoài |

Xác nhận gửi email thành công trước đây là lời PO đã nhận thư, không phải auditor đọc mailbox; từ D-27 chức năng này trở thành lịch sử. Không có quyết định thay PDF thành VIE1934 hoặc xác nhận PDF làpublicdomain.

## D-28 — JSON và loader dùng được trong release

| ID | Quyết định | Nguồn và trạng thái | Tác động |
|---|---|---|---|
| D-28 | Đưa JSON hiện tại vào tài nguyên dành cho release và đồng bộ kiểm tra manifest; giữ nguyên chính văn | PO yêu cầu trực tiếp29/10/2026 sau khi giải thích debug/assets và loader. Cho phép chuẩn bị/build kỹ thuật local, không phải xác nhận quyền/ấn bảnVIE1934 hoặc upload/publish | CHG-014; ADR-010; release candidateassets/purpose; checksum/edition không đổi; readiness/publication approval riêng |

## D-29 — Chuẩn bị gói phát hành sau thiết lập Console

| ID | Quyết định / dữ kiện | Nguồn và giới hạn | Tác động |
|---|---|---|---|
| D-29 | PO báo đã hoàn tất xác minh tài khoản, listing, App content và sử dụng Personal; yêu cầu hoàn thiện bước4 gói phát hành | Yêu cầu trực tiếp29/10/2026; không suy ra Console đã duyệt nội dung, quyền PDF hoặc cho phép Production | CHG-015; ADR-011; cấu hình ký upload local; URLpolicy/khóa/versionCode còn chờ; không thêm donate hoặc tự upload |

D-29 tiếp tục: PO cung cấp URL https://sites.google.com/view/dev7jobs-ngoi-loi/home. Quan sát trang và tích hợp link được ghi tại [policy publication](../releases/1.0.0/privacy-policy-publication.md); đây không phải xác nhận nội dung draft/retention đã được phê duyệt.

D-29/CHG-015 tiếp tục: PO xác nhận retention thư hỗ trợ tối đa12tháng, yêu cầu xóa qua email; ngày hiệu lực/cập nhật29/10/2026. Không chốt SLA30ngày. Local policy cập nhật, không suy ra Google Sites đã cập nhật hoặc release được duyệt.
