# Đánh giá UI/UX và độ đáp ứng requirements

Ngày: 25/10/2026. Đối tượng: prototype Ngôi lời: Bible Kinh Thánh tại `http://127.0.0.1:8765/prototype.html` và file Figma hiện có.

Đây là bản đánh giá trạng thái trước sửa. Kết quả thực hiện và kiểm chứng bản mới nằm trong [Cập nhật thiết kế sau UX review](09-cap-nhat-thiet-ke-sau-ux-review.md); không coi mọi vấn đề dưới đây vẫn còn trên prototype mới.

## 1. Kết luận

Hướng thiết kế phù hợp MVP đọc Kinh Thánh cá nhân: nội dung là trung tâm, điều hướng gọn, có tìm kiếm và tùy chỉnh đọc. Có thể dùng để kiểm chứng hướng sản phẩm sau khi sửa các lỗi ưu tiên. **Chưa đủ căn cứ nghiệm thu toàn bộ MVP hoặc chốt file Figma làm bản bàn giao cuối.**

Các luồng thường gặp đã có trong prototype, nhưng độ tin cậy khi lưu thất bại, nội dung toàn bộ, hoạt động offline trên mobile, phục hồi sau nâng cấp và accessibility native chưa được chứng minh. Không suy ra mức đáp ứng từ số frame hoặc số liên kết Figma.

## 2. Phạm vi và bằng chứng

- Quan sát và thao tác trực tiếp bản đang mở trong trình duyệt: Đọc, chọn sách, tìm địa chỉ hợp lệ/sai, tên viết tắt, trạng thái không có kết quả, nút sửa truy vấn và thông tin nguồn.
- Đọc [requirements](01-yeu-cau-san-pham.md), [backlog](03-product-backlog.md), [đặc tả UX](07-thiet-ke-ux-va-handoff.md) và mã prototype.
- [Báo cáo tự động hiện có](../design/prototype-qa.json) ghi nhận 9 nhóm kiểm tra đạt, không lỗi JavaScript và không tràn ngang ở các viewport 320/360/390/736. Đây là bằng chứng cho các trường hợp đã kiểm tra, không phải toàn bộ acceptance criteria.
- Figma đã có 22 frame, 477 reaction theo ledger đã commit. Ảnh native cho thấy text đã xuống dòng nhưng ô số không chọn còn co hẹp; việc sửa còn lại bị chặn bởi hạn mức công cụ Figma Starter. Không coi Figma đã qua QA cuối.
- Chưa phỏng vấn hoặc quan sát người dùng cuối, chưa kiểm thử TalkBack/VoiceOver hoặc chế độ máy bay trên bản mobile thực. Nhận xét về khả năng khám phá và hiệu quả thao tác là đánh giá chuyên gia, cần kiểm chứng với người dùng.
- Bản đánh giá không thay đổi giao diện hoặc dữ liệu nội dung. Sau kiểm tra đã trả trình duyệt về Cài đặt và giữ cỡ chữ 24 px/giao diện sáng đang có.

## 3. Điểm hợp lý nên giữ

| Điểm tốt | Lợi ích |
|---|---|
| Bốn tab Đọc / Tìm kiếm / Đã lưu / Cài đặt | Dễ hình thành cách dùng, bám nhóm tác vụ thật; không thêm màn hình trang chủ dư thừa |
| Màu giấy ấm, xanh trầm, chính văn serif | Tạo cảm giác đọc sách, phân biệt nội dung với điều khiển; cần duy trì font đủ glyph tiếng Việt |
| Chỉnh chữ Aa nằm ngay màn đọc | Giảm số bước cho tác vụ quan trọng, đặc biệt khi đổi điều kiện ánh sáng hoặc cần chữ lớn |
| Chọn đoạn sách → chương → câu có bước rõ | Phù hợp người biết địa chỉ; có thể quay lại/chọn lại và không tự nhảy sang câu gần nhất |
| Tìm không dấu, địa chỉ và từ khóa dùng chung | Phù hợp thói quen gõ tiếng Việt trên điện thoại |
| Không bắt đăng nhập; giữ dấu trang cục bộ | Hạ rào cản bắt đầu; phù hợp phạm vi MVP đã chọn |
| Có trạng thái rỗng và hành động quay lại đọc | Không để người dùng rơi vào màn hình trắng |
| Chưa thêm audio, AI, cộng đồng, streak hoặc thu phí | Đúng thứ tự ưu tiên; các hướng tương lai không làm loãng bản đầu |

## 4. Vấn đề cần sửa

P1: cần xử lý trước khi nghiệm thu phần liên quan. P2: cải thiện trong vòng thiết kế kế tiếp. Không đồng nhất lỗi prototype với thiếu sót của một ứng dụng đã phát hành.

| ID / mức | Phát hiện | Bằng chứng / ảnh hưởng | Đề xuất và cách xác nhận |
|---|---|---|---|
| UX-01 / P1 | Có thể báo “Đã lưu” dù lưu thất bại | Qua rà soát mã: `persist()` nuốt lỗi `localStorage` bằng `catch {}`, trong khi luồng dấu trang vẫn hiện toast thành công. Chưa mô phỏng hết dung lượng trong trình duyệt người dùng | Hàm lưu trả kết quả; chỉ báo thành công khi ghi được; khi lỗi giữ trạng thái có thể phục hồi, cho thử lại. Thử storage bị chặn/đầy và mở lại. Liên quan FR-09, NFR-04, AC-06.3 |
| UX-02 / P1 — Figma | Ô chương/câu không chọn bị co hẹp | [Ảnh native](../design/screens/figma-native-picker-known-issue.png) cho thấy ô chọn đầu rộng đúng nhưng các ô khác hẹp theo chữ. Chỉ là lỗi file Figma; ô HTML hiện không có lỗi này | Cố định instance 52 × 48 và kiểm tra khoảng cách; đoạn sửa đã lưu ở `scripts/figma/04-number-cell-repair.js`. Chưa xác nhận sửa thành công do quota |
| UX-03 / P2 | Chữ giao diện phụ quá nhỏ | CSS có tên bản nội dung 9 px, nhãn tab 10 px, thông tin phụ 10–13 px. Tăng chữ đọc không làm những nhãn này lớn lên | Thử nhãn tab khoảng 12–14 và hàng điều khiển chính 14–16; giữ độ tương phản, kiểm tra với nhóm người dùng thực. Đây là đề xuất thiết kế, không phải cỡ chữ tối thiểu do WCAG quy định |
| UX-04 / P2 | Màn đọc lặp thông tin, tốn diện tích đầu trang | Có wordmark, tên sách/chương trong thanh chọn, tên sách lớn 38 px và nhãn chương; header 82 px và thanh chọn khoảng 66 px, chưa tính status bar và phần tiêu đề | Thu gọn branding khi đọc, giảm lặp tên sách, để chính văn xuất hiện sớm hơn. Không xóa khả năng chọn đoạn/Aa/chuyển chương |
| UX-05 / P2 | Lưu câu khó tự khám phá | Câu trông như văn bản thông thường nhưng là nút mở hành động. Người mới có thể không biết cần chạm | Gợi ý ngắn lần đầu hoặc hành động có nhãn sau chọn câu; không thêm onboarding bắt buộc. Kiểm chứng người dùng tự lưu được một câu mà không được hướng dẫn |
| UX-06 / P2 | “Sửa tìm kiếm” lại xóa truy vấn | Đã thao tác: nhập “hoa hướng dương” → Sửa tìm kiếm → ô nhập trống | Nút sửa nên giữ truy vấn và focus để chỉnh. Xóa toàn bộ là hành động riêng có nhãn tương ứng |
| UX-07 / P2 | Hướng dẫn tìm kiếm không theo trạng thái | Khi Tìm không dấu đang bật, trạng thái rỗng vẫn gợi “bật tìm không dấu” | Nếu đã bật, gợi đổi từ khóa/kiểm tra chính tả. Chỉ gợi bật khi đang tắt. Có thể tô phần từ khớp trong kết quả để giảm thời gian dò |
| UX-08 / khoảng trống FR-07 | Chưa hỗ trợ danh mục viết tắt và trường hợp mơ hồ | Đã thử `Giăng 1:1` có kết quả, `STK 1:1` không nhận tên sách. Danh mục alias vẫn cần chủ nội dung duyệt | Chốt danh mục tên viết tắt, chạy bộ truy vấn có/không dấu và giải quyết alias trùng. Không tự coi mọi cách gọi ở mọi bản dịch là tương đương |
| UX-09 / trước phát hành | Thông tin ấn bản còn là placeholder | Trang Nguồn chưa có tên bản dịch, phiên bản, đơn vị cung cấp/quyền; kết quả chỉ ghi “Kinh Thánh tiếng Việt” | Phù hợp giai đoạn mockup nếu đánh dấu rõ, nhưng chưa đạt FR-02 và thông tin nguồn ở FR-08 trước phát hành |
| UX-10 / cần kiểm chứng accessibility | Mỗi câu là một button mang toàn bộ nội dung | Có nhãn truy cập, nhưng tạo nhiều điểm focus liên tiếp; chưa đo trải nghiệm đọc bằng trình đọc màn hình hoặc chọn văn bản | Kiểm tra TalkBack/VoiceOver; phân biệt semantics đọc với hành động câu, giữ thao tác có thể truy cập bằng bàn phím. Modal cần trả focus hợp lý và chỉ cho tương tác nội dung bên trong |
| UX-11 / P2 — trang preview | Có hai nút xóa trong ô tìm kiếm | Ảnh trình duyệt thực tế khi ô có focus cho thấy nút xóa native của input search và nút X custom cùng xuất hiện | Giữ một cơ chế xóa có nhãn rõ; kiểm tra trên trình duyệt/thiết bị mục tiêu. Không suy ra mọi browser đều hiển thị giống nhau |
| UX-12 / P2 — trang preview | Khung demo cao hơn vùng xem, thanh tab nằm ngoài viewport | Trong pane đang dùng, khung điện thoại 844 px cộng phần review làm người dùng phải cuộn trang ngoài để tới tab dưới, đồng thời nội dung app còn có vùng cuộn riêng | Cho vùng trải nghiệm thích ứng chiều cao hoặc mở chế độ toàn màn hình, giữ cỡ chữ. Kiểm tra thêm viewport thấp như 360 × 640; đây là vấn đề cách trình bày prototype, chưa phải kết luận app native bị tràn |

### Chuẩn tham chiếu

Đối với Android, hướng dẫn đề xuất vùng chạm tối thiểu **48 × 48 dp**, có thể lớn hơn hình icon hiển thị. Prototype đang có nhiều nút 44 px; cần quy đổi/thiết kế theo nền tảng khi triển khai, không coi CSS px là dp. [Android Accessibility: Touch target size](https://support.google.com/accessibility/android/answer/7101858?hl=en).

WCAG yêu cầu tương phản tối thiểu 4,5:1 cho chữ thông thường và 3:1 cho chữ lớn theo tiêu chí tương ứng. Màu token tốt không chứng minh mọi trạng thái, màu opacity hoặc toàn bộ UI đều đạt. WCAG không quy định một cỡ chữ tối thiểu chung. [W3C: Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

## 5. Đối chiếu toàn bộ yêu cầu chức năng

“Đạt bản thử” chỉ nói đến phạm vi prototype hiện tại; “một phần” có luồng/thiết kế nhưng còn trường hợp hoặc dữ kiện chưa đáp ứng; “chưa kiểm chứng” cần bản mobile hoặc bộ dữ liệu phát hành.

| ID | Trạng thái | Đủ/thiếu ở đâu |
|---|---|---|
| FR-01 — Vào đọc không tài khoản | Đạt bản thử | Mặc định vào đọc; không yêu cầu đăng nhập/thông báo. Cài đặt native lần đầu chưa kiểm tra |
| FR-02 — Metadata và nguồn | Một phần | Có màn nguồn và danh mục 66 sách, nhưng thông tin ấn bản/quyền/phiên bản chưa điền |
| FR-03 — Điều hướng sách/chương/câu | Một phần | Có picker 3 bước và chuyển chương trên dữ liệu mẫu; chưa kiểm tra mọi sách, ranh giới đầu/cuối toàn bộ; Figma còn lỗi ô số |
| FR-04 — Chính văn và cấu trúc đúng | Một phần | Có 113 câu mẫu từ PDF; chưa hiệu đính toàn bộ, chú thích/cấu trúc đặc biệt chưa được chứng nhận đúng |
| FR-05 — Tiếp tục vị trí đọc | Đạt bản thử ở luồng đã kiểm tra | Kiểm tra tự động có giữ đoạn khi đổi tab và nhớ trạng thái; cần thử background/kill/nâng cấp trên app native |
| FR-06 — Offline | Chưa kiểm chứng đầy đủ | Dữ liệu mẫu và tài nguyên local; nhãn Ngoại tuyến là trạng thái mô phỏng. Chưa nghiệm thu chế độ máy bay trên mobile với gói đầy đủ |
| FR-07 — Tham chiếu và alias | Một phần | Tên đầy đủ, không dấu và địa chỉ sai có xử lý; alias như STK chưa có, trường hợp mơ hồ chưa được kiểm tra |
| FR-08 — Tìm từ khóa | Một phần | Hoạt động với bốn chương mẫu, từ hoàn chỉnh/có–không dấu; chưa đủ corpus và mã bản dịch; còn lỗi sửa truy vấn/microcopy |
| FR-09 — Dấu trang | Một phần | Tạo/xóa/mở lại hoạt động ở trường hợp thường; báo lỗi lưu chưa đúng khi storage ghi thất bại |
| FR-10 — Cỡ chữ và theme | Một phần | Có sáng/tối/theo hệ thống, cỡ chữ và lưu lựa chọn; UI phụ chưa cùng scale, chưa thử font hệ thống 200% |
| FR-11 — Tô sáng | Để sau, đúng phạm vi | Should chưa được chọn vào MVP; điểm nhấn câu đích không phải tính năng tô sáng lưu cá nhân |
| FR-12 — Ghi chú | Để sau, đúng phạm vi | Should; không thiếu so với bộ tính năng lõi đã chọn |
| FR-13 — Xuất/nhập | Để sau, đúng phạm vi | Should, phải đi cùng ghi chú khi mở rộng theo yêu cầu đã nêu |
| FR-14 — Chia sẻ | Để sau, đúng phạm vi | Should; chưa đưa vào khi quyền trích dẫn chưa xác minh |
| FR-15 — Thông tin/xóa dữ liệu | Một phần | Có trang dữ liệu, xác nhận/hủy xóa và luồng xóa thường; nguồn còn placeholder, cấu hình backup native và lỗi ghi chưa kiểm chứng |
| FR-16 — Gói lỗi/cập nhật | Mới có thiết kế trạng thái | Figma có khung lỗi; HTML không thực hiện quản lý gói, kiểm tra hash, rollback cập nhật hoặc phục hồi |
| FR-17 — Chuyển PDF và duyệt | Trích xuất xong, nghiệm thu chưa xong | Đã chuyển đủ 2.422 trang; dữ liệu cấu trúc còn 40 chương cần soát chuỗi số ứng viên và chưa được hiệu đính toàn bộ |

Các NFR về p95, 1.000 mục cá nhân, toàn vẹn chính văn, mất dữ liệu sau đóng cưỡng bức/nâng cấp, quyền native và font hệ thống 200% đều chưa thể kết luận từ mockup hoặc chín trường hợp kiểm tra trình duyệt.

## 6. Thứ tự xử lý đề xuất

1. **Trước chốt bản thiết kế:** sửa ô số Figma, phản hồi lưu thất bại, hành động sửa truy vấn và lời hướng dẫn theo trạng thái. Tăng khả năng đọc của nhãn phụ; hướng dẫn chạm câu để lưu.
2. **Trong vòng thử prototype kế tiếp:** thu gọn chrome màn đọc, chốt alias, thử accessibility và vùng chạm; quan sát 5 người thuộc đối tượng mục tiêu thực hiện đọc → chọn đoạn → tìm → lưu → mở lại, không chỉ hỏi thích màu nào. Mẫu này phục vụ phát hiện vấn đề, không đại diện thị trường.
3. **Trước phát hành MVP:** duyệt nguồn/bản dịch/quyền, hoàn thiện dữ liệu chính văn, thử offline trên thiết bị thật, lưu trữ và nâng cấp, gói hỏng/rollback, font 200% và trình đọc màn hình.

Ưu tiên hoàn thiện các điểm này trước khi mở rộng voice search, audio, thói quen đọc hoặc tài khoản. Chưa có cơ sở để cho điểm định lượng về usability hoặc dự đoán retention.

## 7. Ảnh bằng chứng

Trạng thái rỗng vẫn gợi bật Tìm không dấu dù tùy chọn đã bật:

![Bằng chứng trạng thái không có kết quả](../design/audit/search-empty-review.png)

Ô số bị co hẹp trong file Figma, khác với ô HTML:

![Lỗi ô số của Figma](../design/screens/figma-native-picker-known-issue.png)
