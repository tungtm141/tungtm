# Unify CRM — Phần 3 (trang 29–42)

Nguồn là bộ slide “Workshop uCRM cho khách hàng” (`deck/unify-crm.pdf`). Đã đối chiếu ảnh và lớp văn bản của từng trang. Tọa độ ảnh dùng dạng `(x1, y1, x2, y2)` trên ảnh gốc 3840 × 2160 px, tính từ góc trên trái, với mép phải và mép dưới là giới hạn ngoài vùng cắt.

## Trang 29 – Một khiếu nại chạy qua SLA và quy trình

- **Loại trang** — Quy trình (kịch bản demo trực tiếp).
- **Ý chính**
  - Khách Private gọi khiếu nại phí thẻ. Tổng đài viên chọn lý do gọi “Khiếu nại”. Ticket được tự tạo, phân loại và xếp ưu tiên. Khách nhận email xác nhận kèm mã yêu cầu.
  - SLA theo dõi hạn phản hồi đầu và hạn xử lý. Để chuyển L2, tổng đài viên bấm nút động rồi điền loại yêu cầu và nhóm sản phẩm.
  - Khi chuyển sang Pending để chờ khách gửi chứng từ, đồng hồ SLA tạm dừng. Nếu quá hạn, quy trình ghi vi phạm SLA, chuyển L3 và báo lãnh đạo.
  - Phải ghi kết quả xử lý trước khi đóng ticket. Sau khi đóng có khảo sát hài lòng.
- **Tính năng / khái niệm** — Ticket, lý do gọi, phân loại và ưu tiên, email xác nhận, hai hạn SLA, nút động, L2/L3, Pending, vi phạm SLA, khảo sát hài lòng.
- **Ảnh chụp giao diện** — Không. Tám ô trên slide mô tả kịch bản.
- **Số liệu / quy định / cam kết** — “Demo trực tiếp · 8 phút”, “Phản hồi đầu 1 giờ; xử lý 5 ngày làm việc”, “Bắt buộc có kết quả xử lý”. Các mốc và quy tắc tạm dừng, chuyển cấp, đóng ticket nằm trong kịch bản demo. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Thời lượng demo và các mốc SLA, điều kiện đóng, cấp xử lý cụ thể dưới dạng quy định chung.

## Trang 30 – Ticket nào nhận hạn nào?

- **Loại trang** — Bài tập workshop.
- **Ý chính**
  - Bốn quy tắc SLA “Thời hạn xử lý” được xét từ trên xuống. Quy tắc khiếu nại cho khách Priority/Private đứng trước quy tắc khiếu nại chung, sau đó là tra soát giao dịch và yêu cầu dịch vụ.
  - Ticket A là khiếu nại của khách Private, B là khiếu nại của khách ngoài Priority/Private, C là tra soát giao dịch của khách Priority. Câu thêm yêu cầu đổi chỗ quy tắc 1 và 2 rồi xét lại ticket A.
- **Tính năng / khái niệm** — Quy tắc SLA theo thứ tự, điều kiện theo loại ticket và phân khúc, thời hạn xử lý.
- **Ảnh chụp giao diện** — Không. Đây là danh sách quy tắc và thẻ tình huống.
- **Số liệu / quy định / cam kết** — “Bài tập · 5 phút”, “xét từ trên xuống”. Bốn mức trên slide lần lượt là “40 giờ LV”, “80 giờ LV”, “40 giờ LV”, “16 giờ LV” và thuộc bài tập. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Đề bài, thời lượng workshop và việc dùng hạn ví dụ làm cam kết xử lý thực tế.

## Trang 31 – Anh/chị sẽ được hỏi những câu này

- **Loại trang** — Câu hỏi khảo sát cho buổi “Tiếp nhận & xử lý yêu cầu”.
- **Ý chính**
  - YC-03 hỏi CSKH / Quản lý rủi ro các ngưỡng xếp Khẩn hoặc Ưu tiên cao theo số tiền tra soát, phân khúc, báo mất thẻ hoặc nghi gian lận. Câu trả lời dùng để cấu hình bước rẽ nhánh phân loại ưu tiên.
  - YC-04 hỏi CSKH / Pháp chế về hạn phản hồi lần đầu, hạn xử lý theo loại yêu cầu và phân khúc, cách tính thời gian và căn cứ của từng cam kết.
  - YC-05 hỏi CSKH khi nào tạm dừng SLA, ví dụ chờ khách bổ sung hoặc chờ bên thứ ba / tổ chức chuyển mạch, để điền cột “Tạm dừng khi”.
  - YC-07 hỏi trưởng nhóm tiếp nhận cách chia việc (xoay vòng, theo chi nhánh, theo RM hoặc do trưởng nhóm chia thủ công) và số việc đang mở tối đa trên mỗi người.
  - Chân slide dẫn thêm YC-01, 02, 06, 08–12 trong cùng buổi và DL-06, DL-07, DL-08 về quy tắc trùng trong buổi “Dữ liệu”.
- **Tính năng / khái niệm** — Rẽ nhánh ưu tiên, SLA phản hồi và xử lý, tạm dừng SLA, kiểu chia, nhóm nhận và giới hạn tải.
- **Ảnh chụp giao diện** — Không. Đây là bảng câu hỏi trên slide.
- **Số liệu / quy định / cam kết** — “Mỗi cam kết là một quy tắc SLA; ghi thời hạn bằng GIỜ.” “Giờ làm việc hay 24/7” là câu hỏi khảo sát, cùng với việc phân biệt quy định pháp lý và cam kết nội bộ. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Bộ câu hỏi, mã, đầu mối nội bộ và các ngưỡng, cam kết, quy tắc phân bổ của khách hàng.

## Trang 32 – Báo cáo, dashboard, popup

- **Loại trang** — Lịch trình (mở đầu khối 6).
- **Ý chính**
  - Khối trình bày thông tin lãnh đạo thấy khi mở CRM và thông tin tổng đài viên thấy khi nhấc máy.
- **Tính năng / khái niệm** — Báo cáo, dashboard, popup cuộc gọi.
- **Ảnh chụp giao diện** — Không. Đây là slide mở đầu khối.
- **Số liệu / quy định / cam kết** — “Khối 6 · 20 phút” là thời lượng workshop. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Số thứ tự khối và thời lượng workshop.

## Trang 33 – Mỗi báo cáo trả lời một câu hỏi

- **Loại trang** — Nội dung tính năng, kèm màn hình giao diện.
- **Ý chính**
  - Ba dạng báo cáo gồm danh sách, tổng hợp theo nhóm và ma trận hai chiều.
  - Các kiểu hiển thị gồm cột, cột ngang, đường, vùng, vòng, phễu, thẻ số và bảng. Màu, số lẻ, đơn vị và so sánh kỳ trước được đặt ở báo cáo.
  - Bộ mẫu ngân hàng có ví dụ ticket quá hạn SLA và CSAT tháng này. Đường dẫn trên slide là menu trái › Báo cáo › thư mục “Ngân hàng – Báo cáo mẫu”.
- **Tính năng / khái niệm** — Báo cáo, thư mục báo cáo mẫu, dạng tổng hợp, biểu đồ, định dạng hiển thị và so sánh kỳ trước.
- **Ảnh chụp giao diện** — Có, vùng `(1476, 286, 3555, 1528)`. Danh sách Báo cáo có cây thư mục, tìm kiếm, lọc loại và bảng với cột loại, tập dữ liệu, người tạo, lần chạy gần nhất, lịch gửi. Có các hàng mẫu về phân khúc khách, cơ hội, pipeline và lead. Vùng cần che gồm nhận diện tài khoản ở góc trên và tên hiển thị ở cột Người tạo. Ảnh xuất cũng che thông báo, thư mục thử và số đếm của danh sách.
- **Số liệu / quy định / cam kết** — “Ba dạng”, “34 báo cáo mẫu”. Các số đếm khác thuộc môi trường chụp. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Ảnh gốc có tài khoản, thư mục thử và số đếm nội bộ. Số lượng mẫu cần xác nhận trước khi công bố.

## Trang 34 – Mở ra là thấy việc cần làm

- **Loại trang** — Nội dung tính năng, kèm màn hình giao diện.
- **Ý chính**
  - Mỗi ô dashboard lấy một báo cáo. Dashboard xếp vị trí, kích thước các ô và có bộ lọc chung về thời gian và so sánh với kỳ trước.
  - Slide gợi ý bố cục cho từng cấp quản lý. Mẫu “Khiếu nại & Tra soát” có ba thẻ cho khiếu nại và tra soát đang mở, ticket đang mở đã quá hạn SLA, và CSAT trung bình tháng.
  - Ảnh có biểu đồ cột theo nhóm sản phẩm, biểu đồ vòng về kết quả giải quyết, và phần đầu của hai ô về chi nhánh và giá trị giao dịch tra soát theo nhóm sản phẩm. Một số ô ghi “Không áp bộ lọc Thời gian”.
- **Tính năng / khái niệm** — Dashboard ghép từ báo cáo, bộ lọc thời gian, so sánh kỳ trước, thẻ số, biểu đồ, SLA, CSAT.
- **Ảnh chụp giao diện** — Có, vùng `(1476, 286, 3555, 1528)`. Trên cùng là bộ lọc, bên dưới là thẻ số và biểu đồ. Cần che nhận diện tài khoản góc trên. Ảnh xuất cũng che thông báo và giữ số liệu mà slide ghi là minh hoạ.
- **Số liệu / quy định / cam kết** — “Mỗi cấp một dashboard, khoảng 6–8 ô là vừa” là gợi ý bố cục. Ảnh mẫu có thẻ “65”, “19”, “—/5” và số “44” ở giữa biểu đồ vòng. Trục biểu đồ cột có mốc 0, 8, 16, 24. Dòng trạng thái ghi “Cập nhật 06:40 · tự làm mới 5 phút”. **Cần Tùng xác nhận nếu đưa lên site**, nhất là khi nêu chu kỳ làm mới như thông số sản phẩm.
- **Nội dung không nên đưa lên site công khai** — Thông tin tài khoản trên ảnh gốc. Khi dùng ảnh đã che, gắn nhãn “Dữ liệu minh hoạ” để tránh nhầm với số vận hành của khách hàng.

## Trang 35 – Nhấc máy là thấy khách

- **Loại trang** — Nội dung tính năng, kèm màn hình giao diện.
- **Ý chính**
  - Có thể đặt thời điểm mở popup khi đổ chuông, nghe máy hoặc kết thúc cuộc gọi.
  - Ba thẻ cấu hình là “Popup gọi vào”, “Gọi ra và ghi nhận”, “Gắn tự động”. Đường dẫn là Cài đặt › Kênh liên lạc › Cấu hình Popup.
  - Có các vùng đầu trang, cột trái, giữa và phải để đặt nội dung như thông tin khách và ticket đang mở. Slide khuyến nghị mỗi người chỉ thuộc phạm vi một popup.
- **Tính năng / khái niệm** — Popup cuộc gọi, thời điểm kích hoạt, kết nối tổng đài, bố cục theo vùng, phạm vi áp dụng.
- **Ảnh chụp giao diện** — Có, vùng `(1476, 286, 3555, 1528)`. Đây là màn hình cài đặt với ba thẻ và bảng cấu hình, có ví dụ bố cục “Header và Sidebar trái”. Vùng cần che gồm nhận diện tài khoản, tên cấu hình, người tạo và thời gian tạo. Ảnh xuất cũng che thông báo. Slide không có ảnh popup đang hiển thị trong một cuộc gọi.
- **Số liệu / quy định / cam kết** — “Ba phần cấu hình”, “Mỗi người chỉ nên thuộc phạm vi một popup” (khuyến nghị). Ảnh cài đặt mẫu ghi “Cần kết nối tổng đài trước.” **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Ảnh gốc với thông tin tài khoản, tên cấu hình, người tạo và thời gian tạo.

## Trang 36 – Anh/chị sẽ được hỏi những câu này

- **Loại trang** — Câu hỏi khảo sát cho hai buổi “Báo cáo” và “Popup cuộc gọi”.
- **Ý chính**
  - BC-01 hỏi ban lãnh đạo / trưởng các đơn vị về báo cáo định kỳ, người xem, chỉ số, cách tính và file mẫu. BC-02 hỏi trưởng các đơn vị cần thấy gì đầu tiên trên dashboard ở mỗi cấp quản lý.
  - BC-04 hỏi trưởng các đơn vị về phạm vi xem số liệu đơn vị hay toàn hàng, để cấu hình quyền xem báo cáo theo cây vai trò.
  - PU-01 hỏi CSKH / Tổng đài cần thấy ngay thông tin gì khi có cuộc gọi đến, ví dụ thông tin khách, phân khúc, ticket đang mở, sản phẩm đang dùng hoặc cảnh báo gian lận. Kết quả dùng để đặt thành phần và vị trí trong popup.
  - PU-03 hỏi CSKH liệu tổng đài thẻ, tổng đài chung và telesales có cần popup riêng.
- **Tính năng / khái niệm** — Báo cáo định kỳ, chỉ số và cách tính, dashboard theo vai trò, quyền xem theo cây vai trò, thành phần và phạm vi popup.
- **Ảnh chụp giao diện** — Không. Đây là bảng câu hỏi trên slide.
- **Số liệu / quy định / cam kết** — “Mỗi báo cáo một dòng sheet 7” là quy ước workbook. “Mỗi nhóm một popup; một người chỉ nên thuộc một popup” là hướng cấu hình nêu trong bảng. “Ngày / tuần / tháng” là các kỳ được hỏi về báo cáo hiện tại. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Câu hỏi, mã và đầu mối khảo sát, file báo cáo thật, cách tính chỉ số, quyền truy cập và yêu cầu hiển thị cảnh báo của khách hàng.

## Trang 37 – Từ hiểu đến trả lời

- **Loại trang** — Lịch trình (mở đầu khối 7).
- **Ý chính**
  - Khối giới thiệu sheet khảo sát, cách trả lời và phần thực hành ba câu dùng trong khảo sát.
- **Tính năng / khái niệm** — Thu thập yêu cầu cấu hình CRM qua sheet khảo sát của workshop.
- **Ảnh chụp giao diện** — Không. Đây là slide mở đầu khối.
- **Số liệu / quy định / cam kết** — “Khối 7 · 25 phút”, “cùng thử trả lời ba câu thật”. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Lịch, thời lượng và nội dung thực hành khảo sát nội bộ.

## Trang 38 – Một dòng, một câu hỏi, một câu trả lời

- **Loại trang** — Quy trình ghi nhận câu trả lời khảo sát.
- **Ý chính**
  - Sheet “0b. Câu hỏi khảo sát” dành một dòng cho mỗi câu hỏi và câu trả lời. Các cột trên slide gồm mã, câu hỏi, hỏi ai, vì sao hỏi, gợi ý, trả lời và trạng thái.
  - YC-05 minh họa cách điền điều kiện “Tạm dừng khi” của SLA. Câu trả lời mẫu nêu chờ khách bổ sung chứng từ hoặc chờ tổ chức thẻ phản hồi tra soát. Ô gợi ý trống và trạng thái là “Đã trả lời”.
  - Sheet ghi người và ngày trả lời. Câu mã XN-xx đưa giả định trong cấu hình mẫu cho ngân hàng xác nhận hoặc sửa.
- **Tính năng / khái niệm** — Điều kiện tạm dừng SLA, cấu hình mẫu, xác nhận giả định và theo dõi trạng thái trong sheet khảo sát.
- **Ảnh chụp giao diện** — Không. Bảng trên slide minh họa một dòng của sheet.
- **Số liệu / quy định / cam kết** — “Một dòng, một câu hỏi, một câu trả lời”, “Kèm người trả lời và ngày trả lời”. Các trạng thái là “Chưa hỏi”, “Đã trả lời”, “Cần làm rõ”, “Không áp dụng”. Điều kiện tạm dừng trong YC-05 là câu trả lời ví dụ. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Sheet, mã khảo sát, câu trả lời và danh tính người trả lời thực tế, giả định cấu hình chưa duyệt.

## Trang 39 – Cụ thể, có ví dụ, có ngoại lệ, có con số

- **Loại trang** — Quy trình (hướng dẫn trả lời khảo sát).
- **Ý chính**
  - Khi mô tả thời hạn, nêu rõ loại khiếu nại và mốc xử lý. Khi mô tả nhóm ưu tiên, ghi tên phân khúc và kèm một ticket gần đây đã ẩn thông tin.
  - Khi mô tả cách phân bổ, ghi cả ngoại lệ. Ví dụ chia luân phiên và giao thẳng cho RM đối với khách đã có RM.
  - Khi mô tả tiêu chí Khẩn, nêu ngưỡng số tiền. Ví dụ tra soát trên slide chừa trống ô điền ngưỡng.
- **Tính năng / khái niệm** — Hạn xử lý khiếu nại, phân khúc Priority/Private, phân bổ luân phiên, phân bổ theo RM, ngưỡng ưu tiên.
- **Ảnh chụp giao diện** — Không. Bốn ô trình bày các ví dụ về cách trả lời.
- **Số liệu / quy định / cam kết** — “Khiếu nại thẻ xong trong 10 ngày làm việc.”, “Luân phiên, trừ khách đã có RM: giao thẳng RM đó.” và “Tra soát từ [__] triệu đồng trở lên là Khẩn.” đều là ví dụ hướng dẫn. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Ticket chưa ẩn thông tin, ngưỡng nghiệp vụ, ngoại lệ phân bổ và việc dùng thời hạn ví dụ làm cam kết xử lý thực tế.

## Trang 40 – Trả lời thử ba câu thật

- **Loại trang** — Bài tập workshop theo nhóm.
- **Ý chính**
  - DL-06 hỏi Quản lý dữ liệu / KYC về tiêu chí trùng khách hàng. Các khả năng được hỏi gồm CCCD, số điện thoại, số điện thoại kết hợp họ tên, hoặc MST đối với doanh nghiệp.
  - YC-06 hỏi CSKH về mốc cảnh báo, người nhận trước khi quá hạn và cấp nhận, số cấp leo thang sau khi quá hạn.
  - TC-09 hỏi Tuân thủ / Kiểm toán về dữ liệu cần xem ngoài cây báo cáo và quyền đọc hay sửa. Ví dụ nêu Tuân thủ xem mọi khiếu nại và Kiểm toán chỉ đọc. Cả ba ô trả lời còn trống.
- **Tính năng / khái niệm** — Tiêu chí trùng khách hàng, cảnh báo SLA, leo thang quá hạn, phạm vi dữ liệu ngoài cây báo cáo, quyền đọc và sửa.
- **Ảnh chụp giao diện** — Không. Ba thẻ và các ô trống là bố cục bài tập.
- **Số liệu / quy định / cam kết** — “Làm thử · 10 phút · theo nhóm”. Tiêu chí trùng, mốc cảnh báo, các cấp leo thang và ngoại lệ quyền đều là nội dung cần trả lời. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Câu hỏi và câu trả lời nội bộ, tiêu chí đối sánh định danh, quyền truy cập, ngưỡng và đầu mối cảnh báo của khách hàng.

## Trang 41 – Năm bước tiếp theo

- **Loại trang** — Quy trình triển khai sau workshop.
- **Ý chính**
  - BASE gửi sheet khảo sát và đề xuất lịch làm việc. Các đơn vị ngân hàng đọc câu hỏi được giao và tập hợp quy định, sơ đồ tổ chức, file báo cáo đang dùng.
  - Hai bên làm việc theo chủ đề, trả lời và ghi trạng thái từng câu. BASE điền cấu hình từ câu trả lời, gửi tóm tắt thay đổi để ngân hàng duyệt.
  - Hai bên cấu hình UAT, kiểm thử theo kịch bản nghiệp vụ và nghiệm thu.
- **Tính năng / khái niệm** — Khảo sát yêu cầu, chuyển câu trả lời thành cấu hình CRM, duyệt thay đổi, UAT và nghiệm thu.
- **Ảnh chụp giao diện** — Không. Slide liệt kê các bước và bên phụ trách.
- **Số liệu / quy định / cam kết** — “Năm bước tiếp theo”, “gửi bản tóm tắt thay đổi để ngân hàng duyệt”, “Cấu hình UAT, kiểm thử theo kịch bản nghiệp vụ, nghiệm thu”. Slide nêu phân công cho dự án và chưa ghi mốc ngày. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Lịch đề xuất, tài liệu vận hành ngân hàng, kế hoạch phân công, phê duyệt, UAT và nghiệm thu riêng của khách hàng.

## Trang 42 – Hỏi đáp

- **Loại trang** — Lịch trình (mở đầu khối 8).
- **Ý chính**
  - Khối dành cho hỏi đáp về khái niệm, cách trả lời khảo sát và lịch làm việc tiếp theo.
- **Tính năng / khái niệm** — Hỏi đáp chung về nội dung workshop.
- **Ảnh chụp giao diện** — Không. Đây là slide mở đầu khối.
- **Số liệu / quy định / cam kết** — “Khối 8 · 15 phút” là thời lượng hỏi đáp. **Cần Tùng xác nhận nếu đưa lên site.**
- **Nội dung không nên đưa lên site công khai** — Thời lượng hỏi đáp và lịch làm việc với khách hàng.

## Tóm tắt phần

- Demo kết hợp cuộc gọi, ticket và email xác nhận. Ticket được tự tạo, phân loại và xếp ưu tiên từ lý do gọi đã chọn.
- Nút động thu thập loại yêu cầu và nhóm sản phẩm khi chuyển L2. Kịch bản có bước ghi vi phạm SLA, chuyển L3, ghi kết quả xử lý và khảo sát sau khi đóng.
- SLA phân biệt hạn phản hồi lần đầu và hạn xử lý. Bài tập minh họa thứ tự xét quy tắc theo loại yêu cầu và phân khúc. Demo minh họa tạm dừng đồng hồ ở trạng thái Pending để chờ chứng từ.
- Khảo sát làm rõ rẽ nhánh phân loại, kiểu chia việc, nhóm nhận, giới hạn tải, cảnh báo sắp quá hạn và cấp leo thang.
- Báo cáo hỗ trợ danh sách, tổng hợp theo nhóm, ma trận hai chiều và nhiều kiểu biểu đồ. Định dạng hiển thị và so sánh kỳ trước được đặt ở báo cáo.
- Dashboard ghép báo cáo thành ô, có bộ lọc thời gian và lựa chọn so sánh. Mẫu minh họa các chỉ số SLA, CSAT và kết quả giải quyết.
- Popup cuộc gọi có thời điểm kích hoạt và các vùng bố cục để hiện thông tin khách, ticket đang mở. Màn hình cấu hình có phần gọi vào, gọi ra và ghi nhận, gắn tự động.
- Các câu hỏi về quyền theo cây vai trò, ngoại lệ đọc/sửa ngoài cây và tiêu chí trùng khách hàng phục vụ thu thập yêu cầu triển khai.

## Câu hỏi/không chắc

- Tùng xác nhận phạm vi sử dụng kịch bản SLA trang 29 và các hạn hoặc điều kiện ở trang 30, 38, 39. Cách tính giờ, điều kiện tạm dừng và quy tắc leo thang cần dựa trên cấu hình đã duyệt.
- Tùng xác nhận con số 34 báo cáo mẫu và cách diễn đạt gợi ý 6–8 ô dashboard hoặc chu kỳ tự làm mới thấy trong ảnh minh hoạ.
- Tùng xác nhận cách diễn đạt khuyến nghị một popup mỗi người và yêu cầu kết nối tổng đài. Để minh họa popup trong cuộc gọi cần ảnh khác, vì trang 35 chỉ có màn hình cấu hình.
- Các slide khảo sát để ngỏ ngưỡng ưu tiên, tiêu chí trùng, mốc cảnh báo, giới hạn phân bổ và phạm vi quyền ở từng đơn vị.

## Danh sách ảnh xuất

Ba ảnh WebP chất lượng 80, kích thước 1400 × 836 px, đã mở lại từng tệp để kiểm tra vùng cắt và khối che xám đặc.

| Tệp | Trang | Nội dung | Vùng che | Số liệu demo | Alt VI đề xuất | Alt EN đề xuất |
| --- | --- | --- | --- | --- | --- | --- |
| [p33-danh-sach-bao-cao.webp](../assets/unify-crm/p33-danh-sach-bao-cao.webp) | 33 | Danh sách báo cáo và thư mục mẫu ngân hàng (59.022 byte) | Góc trên bên phải (avatar và thông báo), số đếm ở bộ lọc bên trái, thư mục thử, các tên ở cột Người tạo, số đếm/phân trang dưới bảng | Không có chỉ số nghiệp vụ. Số 34 là số báo cáo trong thư mục mẫu | Danh sách báo cáo Unify CRM với thư mục báo cáo mẫu ngân hàng và bộ lọc loại báo cáo | Unify CRM report list with the banking templates folder and a report type filter |
| [p34-dashboard-khieu-nai-va-tra-soat.webp](../assets/unify-crm/p34-dashboard-khieu-nai-va-tra-soat.webp) | 34 | Dashboard mẫu “Khiếu nại & Tra soát” (31.082 byte) | Góc trên bên phải (avatar và thông báo) | Có. Giữ các số trên thẻ và biểu đồ, gắn nhãn “Dữ liệu minh hoạ” | Dashboard khiếu nại và tra soát với thẻ SLA, CSAT và biểu đồ kết quả, dùng dữ liệu minh hoạ | Complaints and transaction inquiries dashboard with SLA and CSAT cards and a resolution chart, using sample data |
| [p35-cau-hinh-popup-cuoc-goi.webp](../assets/unify-crm/p35-cau-hinh-popup-cuoc-goi.webp) | 35 | Màn hình cài đặt popup cuộc gọi (26.660 byte) | Góc trên bên phải (avatar và thông báo), tên popup, người tạo và thời gian tạo trong hàng cấu hình | Không có chỉ số nghiệp vụ hay dữ liệu khách hàng hiển thị | Màn hình cấu hình popup cuộc gọi với thời điểm mở và các thẻ gọi vào, gọi ra và gắn tự động | Call popup settings with trigger options and tabs for inbound calls, outbound logging, and automatic linking |
