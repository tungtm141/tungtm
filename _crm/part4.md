# Unify CRM · Phần 4 · Trang 43–55

Nguồn nội bộ là tài liệu *Workshop uCRM cho khách hàng*, `deck/unify-crm.pdf`. Đã đối chiếu ảnh render với lớp văn bản của cả 13 trang và đọc riêng các vùng giao diện ở độ phân giải gốc. Tọa độ bên dưới theo ảnh gốc 3840 × 2160 px, dạng `(trái, trên, phải, dưới)`, tính từ góc trên trái và không lấy mép phải, mép dưới.

## Trang 43 – Các buổi làm việc tiếp theo

- **Loại trang** — Lịch trình.
- **Ý chính**
  - Bảng chốt lịch ghép từng buổi với nhóm câu hỏi, số câu và các đơn vị tham dự. Hai cột ngày và đầu mối của cả bảy buổi đều để trống.
  - Tổ chức & phân quyền mời Vận hành, Nhân sự, Tuân thủ và An toàn thông tin. Dữ liệu & đối tượng mời Quản lý dữ liệu/KYC, Bán lẻ, Tài chính và CNTT. Tiếp nhận & xử lý yêu cầu mời CSKH, Quản lý rủi ro, Pháp chế và trưởng nhóm tiếp nhận.
  - Bán hàng mời Bán lẻ/SME. Báo cáo mời Ban lãnh đạo, trưởng các đơn vị và Pháp chế. Popup cuộc gọi mời CSKH/Tổng đài. Môi trường & kênh (IT) mời CNTT, An toàn thông tin, Nhân sự và CSKH.
- **Tính năng / khái niệm Unify CRM** — Tổ chức và phân quyền, dữ liệu và đối tượng, tiếp nhận và xử lý yêu cầu, bán hàng, báo cáo, popup cuộc gọi, môi trường và kênh. Trang liệt kê chủ đề workshop.
- **Ảnh chụp giao diện** — Không có. Trang là bảng lịch.
- **Số liệu / quy định / cam kết** — Các cặp mã và số câu ghi trên bảng gồm “TC-01 → 10” / “10”, “DL-01 → 09” / “9”, “YC-01 → 12” / “12”, “BH-01 → 05” / “5”, “BC-01 → 04” / “4”, “PU-01 → 03” / “3”, và “ND, EM, TD, CH, MT” / “23”. Đây là số câu hỏi workshop, **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Bảng lịch, mã và số câu hỏi nội bộ, danh sách đơn vị tham dự, lịch và đầu mối khi được bổ sung.

## Trang 44 – Môi trường & kênh

- **Loại trang** — Khác, trang mở đầu mục 09 của workshop.
- **Ý chính**
  - Mục dành cho khối IT giới thiệu phạm vi Form 2 gồm người dùng, hộp thư, tổng đài và chat.
  - Buổi làm việc cũng đề cập môi trường UAT, Production và cách xử lý thông tin đăng nhập an toàn.
- **Tính năng / khái niệm Unify CRM** — Form 2, người dùng, hộp thư, tổng đài, chat, UAT, Production, thông tin đăng nhập.
- **Ảnh chụp giao diện** — Không có. Trang là bìa mở mục.
- **Số liệu / quy định / cam kết** — “Khối IT · 60 phút” là thời lượng workshop, **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Số thứ tự mục, thời lượng và phân công khối tham dự trong workshop.

## Trang 45 – Form 2 là riêng của từng môi trường

- **Loại trang** — Quy trình.
- **Ý chính**
  - Tư vấn viên và các khối nghiệp vụ điền Form 1 cho đối tượng, trường, quyền, SLA, quy trình, báo cáo và popup. Form 1 định nghĩa vai trò, profile và nhóm.
  - Đội CNTT ngân hàng điền Form 2 cho người dùng, hộp thư, tổng đài và chat. Form 2 tham chiếu vai trò, profile và nhóm theo đúng tên ở Form 1.
  - Triển khai áp dụng Form 1 trước và dùng chung bản cấu hình từ UAT lên Production. Mỗi môi trường có Form 2 riêng vì người dùng, địa chỉ hộp thư và máy chủ tổng đài khác nhau.
- **Tính năng / khái niệm Unify CRM** — Cấu hình nghiệp vụ, đối tượng, trường, quyền, SLA, quy trình, báo cáo, popup, vai trò, profile, nhóm, cấu hình người dùng và kênh theo môi trường.
- **Ảnh chụp giao diện** — Không có. Trang là bảng so sánh hai form.
- **Số liệu / quy định / cam kết** — Form 1 “Dùng chung: chuyển nguyên từ UAT lên Production”. Form 2 “Mỗi môi trường một bản riêng”, áp “Sau Form 1” và “Gọi vai trò, profile, nhóm của Form 1 bằng TÊN”. Các quy tắc triển khai này **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Phân công điền biểu mẫu cho đội tư vấn, khối nghiệp vụ và CNTT của ngân hàng. Giữ nội bộ các bản form đã điền và thông tin môi trường cụ thể.

## Trang 46 – Một dòng cho mỗi nhân viên

- **Loại trang** — Màn hình giao diện.
- **Ý chính**
  - Form người dùng ghi một dòng cho mỗi nhân viên, gồm tên đăng nhập, họ tên, email và trạng thái. Vai trò, profile và nhóm lấy theo tên đã chốt ở Form 1.
  - Form không có cột mật khẩu. Khi ngừng sử dụng tài khoản, hướng dẫn của slide là khóa tài khoản và chuyển bản ghi cho người khác.
  - Màn hình có tìm kiếm theo tên, email hoặc máy lẻ, các bộ lọc Role, Profile, Nhóm và Trạng thái, cùng nút tải lên và thêm người dùng. Giao diện mô tả Role quyết định thấy dữ liệu của ai, Profile quyết định được làm gì.
- **Tính năng / khái niệm Unify CRM** — Tài khoản người dùng, Role, Profile, nhóm, trạng thái hoạt động, tìm kiếm/lọc, tải danh sách, khóa tài khoản và chuyển bản ghi.
- **Ảnh chụp giao diện** — Có. Vùng `(1474, 286, 3553, 1528)` là màn hình Cài đặt › Người dùng & Truy cập › Người dùng, với bảng Họ tên, Email, Role, Profile và Trạng thái. Đã che avatar và thông báo ở thanh trên, cùng avatar, tên hiển thị/tên đăng nhập và email của cả 10 dòng đang hiển thị. Giữ tổng `44 / 44 người dùng` của ảnh demo.
- **Số liệu / quy định / cam kết** — “Một dòng cho mỗi nhân viên”, “Form không bao giờ chứa mật khẩu”, “Khoá tài khoản và chuyển bản ghi cho người khác”. Ảnh ghi “44 / 44 người dùng”. Các quy tắc và số liệu này **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Bản chụp chưa che, định danh và email trong bảng, danh sách nhân viên và phân quyền thực tế của khách hàng.

## Trang 47 – Thư khách gửi thành việc cần làm

- **Loại trang** — Màn hình giao diện.
- **Ý chính**
  - Form ghi một dòng cho mỗi hộp thư, gồm địa chỉ, thiết lập thư vào và thư ra, bảo mật, người phụ trách và hàng đợi.
  - Hộp thư Microsoft 365 và Google dùng OAuth theo hướng dẫn trên slide. Thông tin đăng nhập được xử lý bên ngoài form.
  - Các mục cấu hình gồm lọc và tiếp nhận, ánh xạ trường, nhận diện khách, tự động tạo ticket và nhật ký lọc thư. Màn hình mở mục Lọc và tiếp nhận, có danh sách quy tắc, kết quả mặc định, công tắc nhận trả lời vào luồng đã có ticket và phần thư gần đây.
  - Trong ảnh minh họa, quy tắc thử nghiệm chặn thư theo tiêu đề và dòng “Kết quả mặc định” hiển thị “Tương tác + Liên hệ”.
- **Tính năng / khái niệm Unify CRM** — Kênh email, hộp thư, thư vào/ra, OAuth, người phụ trách, hàng đợi, quy tắc tiếp nhận, ánh xạ trường, nhận diện khách, ticket, tương tác, liên hệ và nhật ký.
- **Ảnh chụp giao diện** — Có. Vùng `(1474, 286, 3553, 1528)` là màn hình mở hộp thư theo chú thích slide, với mục Lọc và tiếp nhận đang mở. Thanh điều hướng bên trái trong ảnh đang tô sáng “Tổng đài (Voice)”. Đã che avatar và thông báo ở thanh trên. Khu vực thư gần đây trống, không hiển thị địa chỉ hộp thư hoặc thông tin khách hàng. Giữ quy tắc có chuỗi `-TEST` vì hiển thị rõ là dữ liệu thử.
- **Số liệu / quy định / cam kết** — “Mỗi hộp thư một dòng”, “Microsoft 365, Google dùng OAuth”. Ảnh có các nhãn “Khớp 7 ngày” và “8 thư mới nhất”. Các chi tiết này **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Địa chỉ hộp thư thật, thông tin đăng nhập, máy chủ và thông số kết nối, người phụ trách, hàng đợi, quy tắc và nhật ký thực tế. Giữ ảnh dưới nhãn “Dữ liệu minh hoạ”.

## Trang 48 – Mỗi thư xét từ trên xuống

- **Loại trang** — Quy trình.
- **Ý chính**
  - CRM xét thư đến theo thứ tự từ trên xuống. Quy tắc khớp đầu tiên quyết định cách xử lý. Ngân hàng chọn kết quả mặc định cho thư không khớp quy tắc phía trên.
  - Sơ đồ đưa ví dụ thư tự động hoặc trả lời vắng mặt được lưu thành tương tác, tiêu đề chứa “Tra soát” tạo ticket, thư quảng cáo hoặc bản tin bị bỏ qua.
  - Có bốn kết quả trên sơ đồ gồm bỏ qua, lưu thành tương tác, chỉ ghi nhận liên hệ và tạo ticket. Có công tắc để luôn tiếp nhận thư trả lời vào luồng đã có ticket.
- **Tính năng / khái niệm Unify CRM** — Thứ tự quy tắc tiếp nhận thư, quy tắc hệ thống, quy tắc mặc định, tương tác, liên hệ, ticket, thư trả lời trong luồng ticket.
- **Ảnh chụp giao diện** — Không có. Trang là sơ đồ minh họa quy tắc.
- **Số liệu / quy định / cam kết** — “Quy tắc đầu tiên khớp quyết định số phận của thư”, “Bỏ qua · Lưu thành tương tác · Chỉ ghi nhận liên hệ · Tạo ticket”, “Thư trả lời vào luồng đã có ticket luôn được nhận (có công tắc)”. Các hành vi được mô tả **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Cấu hình tiếp nhận của ngân hàng, địa chỉ hộp thư thật hoặc cách xử lý mặc định đã chốt. Các ví dụ trên slide cần giữ ngữ cảnh minh họa nếu sử dụng.

## Trang 49 – Nối tổng đài với CRM

- **Loại trang** — Màn hình giao diện.
- **Ý chính**
  - Slide mô tả một kết nối tổng đài cho mỗi hệ thống CRM. Nhà cung cấp cấp khoá truy cập để nhập trực tiếp trên màn hình cấu hình.
  - Cần ánh xạ agent ↔ máy lẻ ↔ người dùng CRM để người dùng có popup. Đầu số và IVR quyết định nhóm nhận cuộc gọi và popup hiển thị.
  - Màn hình Tổng đài (Voice) cho biết kết nối dùng để nhận/quay số và tự tạo Interaction cuộc gọi. Ảnh đang ở trạng thái chưa có kết nối, với nút “Thêm kết nối” để chọn từ catalog.
- **Tính năng / khái niệm Unify CRM** — Kết nối tổng đài (Voice), khoá truy cập, ánh xạ agent–máy lẻ–người dùng, đầu số, IVR, nhóm tiếp nhận, popup và Interaction cuộc gọi.
- **Ảnh chụp giao diện** — Có. Vùng `(1474, 286, 3553, 1528)` là Cài đặt › Kênh liên lạc › Tổng đài (Voice), trạng thái chưa kết nối. Đã che avatar và thông báo ở thanh trên. Màn hình không hiện khoá truy cập, đầu số, máy lẻ hay cấu hình kết nối.
- **Số liệu / quy định / cam kết** — “Mỗi hệ thống CRM một kết nối tổng đài”, “Thiếu ánh xạ thì người đó không có popup”. Hai điều kiện này **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Khoá truy cập, thông số kết nối, nhà cung cấp của khách hàng, ánh xạ agent và máy lẻ, đầu số, IVR hoặc quy tắc phân phối đang dùng.

## Trang 50 – Gọi ra: những gì ngân hàng quyết định

- **Loại trang** — Câu hỏi khảo sát.
- **Ý chính**
  - Ngân hàng cần quyết định có yêu cầu xác nhận trước khi gọi, có danh sách không gọi (DNC) và ai được phép gọi ngoại lệ.
  - Chốt có bắt buộc ghi nhận cuộc gọi, mở form khi nghe máy hay khi kết thúc, và trường nào bắt buộc trong số kết quả, lý do gọi, hẹn gọi lại, ghi chú.
  - Hỏi có tự gắn cuộc gọi vào bản ghi đang mở và bản ghi cha, với ví dụ gọi từ ticket. Hỏi có bật tự nhận khách theo số ở cả chiều gọi vào và gọi ra.
- **Tính năng / khái niệm Unify CRM** — Xác nhận gọi ra, DNC, ngoại lệ, form ghi nhận cuộc gọi, trường bắt buộc, gắn cuộc gọi với bản ghi và bản ghi cha, nhận diện khách theo số điện thoại.
- **Ảnh chụp giao diện** — Không có. Trang là bảng thiết lập và câu hỏi cần chốt.
- **Số liệu / quy định / cam kết** — Các lựa chọn như “Ai được gọi ngoại lệ?”, “Trường nào bắt buộc?” và “Có bật cho cả hai chiều không?” còn ở dạng câu hỏi. Mọi mô tả về tùy chọn thực tế hoặc giá trị mặc định **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Câu hỏi khảo sát nội bộ, chính sách DNC và danh sách ngoại lệ, các lựa chọn đã chốt riêng cho khách hàng.

## Trang 51 – Chat: bốn điều cần chốt

- **Loại trang** — Câu hỏi khảo sát.
- **Ý chính**
  - Chọn kênh và nền tảng chat. Slide mô tả một cấu hình chat trên mỗi hệ thống CRM, có kênh mặc định.
  - Chốt có tự tạo liên hệ cho người chat chưa có trong CRM.
  - Ánh xạ trạng thái hội thoại sang CRM và chốt hội thoại tạo ticket hay chỉ lưu tương tác.
  - Ánh xạ agent chat với người dùng CRM và xác định giờ trực, ngoài giờ.
- **Tính năng / khái niệm Unify CRM** — Cấu hình chat, kênh mặc định, tự tạo liên hệ, ánh xạ trạng thái, ticket, tương tác, ánh xạ agent, giờ trực.
- **Ảnh chụp giao diện** — Không có. Trang trình bày bốn nhóm thiết lập bằng thẻ nội dung.
- **Số liệu / quy định / cam kết** — “Mỗi hệ thống CRM một cấu hình chat, có kênh mặc định” **cần Tùng xác nhận nếu đưa lên site**. Các lựa chọn cụ thể còn cần chốt trong workshop.
- **Không nên công khai** — Câu hỏi khảo sát, nền tảng và kênh đang dùng, danh sách agent, giờ trực và cách xử lý ngoài giờ của khách hàng.

## Trang 52 – UAT và Production: chung gì, riêng gì

- **Loại trang** — Quy trình.
- **Ý chính**
  - Form 1 có một bản cấu hình nghiệp vụ. Đội triển khai làm và kiểm thử trên UAT, sau đó chuyển nguyên lên Production khi nghiệm thu xong.
  - Form 2 bản UAT dùng người dùng kiểm thử, hộp thư và kết nối tổng đài kiểm thử. Form 2 bản Production dùng toàn bộ nhân viên, hộp thư thật, kết nối tổng đài và chat thật.
  - Người dùng, hộp thư và kết nối của mỗi môi trường được thiết lập riêng.
- **Tính năng / khái niệm Unify CRM** — UAT, Production, chuyển cấu hình nghiệp vụ, cấu hình người dùng và kết nối theo môi trường.
- **Ảnh chụp giao diện** — Không có. Trang là sơ đồ dùng chung và riêng theo môi trường.
- **Số liệu / quy định / cam kết** — “Một bản. Làm và kiểm thử trên UAT, nghiệm thu xong thì chuyển nguyên lên Production”, “Không chép người dùng, hộp thư hay kết nối từ UAT sang Production”. Các hướng dẫn triển khai này **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Danh sách người dùng, hộp thư và kết nối theo môi trường, thông tin và kế hoạch nghiệm thu/chuyển cấu hình của khách hàng.

## Trang 53 – Nhập trên màn hình, không gửi qua file

- **Loại trang** — Quy trình.
- **Ý chính**
  - Form để trạng thái “Cần cấu hình” trong ô đăng nhập. Mật khẩu, khoá API, token và khoá bí mật do cán bộ được ngân hàng giao nhập trực tiếp trên màn hình cấu hình của từng môi trường.
  - Dùng OAuth khi có thể. Slide nêu hộp thư Microsoft 365 và Google làm ví dụ đăng nhập bằng OAuth.
  - Hướng dẫn cấm gửi thông tin đăng nhập qua email, chat hoặc file đính kèm, kể cả gửi cho đội triển khai.
- **Tính năng / khái niệm Unify CRM** — Màn hình cấu hình theo môi trường, OAuth cho hộp thư, thông tin xác thực và thao tác cấu hình của người có quyền.
- **Ảnh chụp giao diện** — Không có. Trang trình bày hướng dẫn bảo mật.
- **Số liệu / quy định / cam kết** — “Ô đăng nhập trong form luôn ghi ‘Cần cấu hình’”, “Không gửi qua email, chat hay file đính kèm”, “OAuth khi có thể”. Khi trích các quy định hoặc mô tả phương thức đăng nhập, **cần Tùng xác nhận nếu đưa lên site**.
- **Không nên công khai** — Thông tin đăng nhập thực, cách phân công người có quyền, thông số cấu hình và biểu mẫu nội bộ đã điền.

## Trang 54 – Khối IT sẽ được hỏi những câu này (1/2)

- **Loại trang** — Câu hỏi khảo sát.
- **Ý chính**
  - **ND-01** hỏi Nhân sự/CNTT về chuẩn tên đăng nhập (email công ty hoặc AD), chức danh, đơn vị và quản lý trực tiếp để điền sheet 1, với Vai trò/Profile/Nhóm tham chiếu tên từ Form 1.
  - **ND-02** hỏi An toàn thông tin về AD/SSO hay mật khẩu riêng của CRM, chính sách mật khẩu và khóa tài khoản để xác định cách cấp tài khoản.
  - **EM-02** hỏi CNTT về máy chủ thư (Microsoft 365, Google hoặc Exchange tại chỗ), proxy, tường lửa, chứng chỉ nội bộ và cổng mở từ máy chủ CRM để điền Loại, Thư vào/ra và Bảo mật.
  - **EM-04** hỏi CSKH cách phân loại thư tự động, quảng cáo, thông báo hệ thống và thư nội bộ để quyết định tạo ticket, lưu hoặc bỏ theo quy tắc tiếp nhận.
  - **EM-07** hỏi trưởng nhóm tiếp nhận về người phụ trách hoặc hàng đợi mặc định khi thư không khớp quy tắc.
- **Tính năng / khái niệm Unify CRM** — Cấp tài khoản, AD/SSO như phương án khảo sát, Vai trò/Profile/Nhóm, thiết lập thư vào/ra, quy tắc email, ticket, người phụ trách và hàng đợi mặc định.
- **Ảnh chụp giao diện** — Không có. Trang là bảng câu hỏi Form 2 về Người dùng & Email.
- **Số liệu / quy định / cam kết** — “Vai trò / Profile / Nhóm lấy tên từ Form 1”, “mật khẩu KHÔNG ghi vào form”. Các quy định này **cần Tùng xác nhận nếu đưa lên site**. Các phương án AD/SSO và hạ tầng thư xuất hiện dưới dạng câu hỏi.
- **Không nên công khai** — Nguyên bảng câu hỏi, mã và phân công khảo sát, danh sách nhân viên, chuẩn định danh, chính sách đăng nhập, cấu hình hạ tầng email và các quy tắc xử lý thư của khách hàng.

## Trang 55 – Khối IT sẽ được hỏi những câu này (2/2)

- **Loại trang** — Câu hỏi khảo sát.
- **Ý chính**
  - **TD-01** hỏi CNTT/nhà cung cấp về bên cung cấp tổng đài, API/CTI và đầu mối kỹ thuật. Nhà cung cấp cấp khoá truy cập để nhập trực tiếp.
  - **TD-03** hỏi CSKH danh sách ánh xạ agent ↔ máy lẻ ↔ người dùng CRM để bật popup cho người tương ứng.
  - **TD-04** hỏi CSKH/Pháp chế về danh sách không được gọi và nội dung phải ghi nhận sau cuộc gọi, như kết quả, lý do và hẹn gọi lại.
  - **CH-01** hỏi CSKH/Marketing về nền tảng và kênh chat hiện dùng để điền sheet 4. Zalo OA, Facebook, web chat và app ngân hàng được nêu trong câu hỏi.
  - **CH-02** hỏi CSKH chat tạo ticket hay chỉ lưu tương tác và trạng thái hội thoại ánh xạ thế nào sang CRM.
  - **MT-01** hỏi CNTT về các môi trường và người duyệt việc chuyển cấu hình từ UAT lên Production.
- **Tính năng / khái niệm Unify CRM** — Tích hợp tổng đài qua API/CTI như phương án khảo sát, ánh xạ agent, popup, DNC, ghi nhận cuộc gọi, kênh chat, ticket, tương tác, ánh xạ trạng thái, UAT và Production.
- **Ảnh chụp giao diện** — Không có. Trang là bảng câu hỏi Form 2 về Tổng đài, Chat và Môi trường.
- **Số liệu / quy định / cam kết** — “Thiếu ánh xạ = không bật popup cho người đó”, “Form 1 dùng chung”, “Form 2 làm riêng mỗi môi trường”. Những điều kiện này **cần Tùng xác nhận nếu đưa lên site**. Danh sách kênh chat là ví dụ trong câu hỏi khảo sát.
- **Không nên công khai** — Nguyên bảng câu hỏi, mã và người được hỏi, thông tin nhà cung cấp và đầu mối kỹ thuật, danh sách máy lẻ, DNC, chi tiết hạ tầng/kênh của khách hàng và người duyệt triển khai.

## Danh sách ảnh giao diện đã xuất

Ba tệp WebP đều có kích thước 1400 × 836 px và xuất ở chất lượng 80. Vùng cắt chung là `(1474, 286, 3553, 1528)` trên ảnh gốc. Cả ba tệp đã được mở lại để kiểm tra các vùng che màu xám đặc.

| Tệp | Trang và nội dung | Vùng che trên ảnh gốc | Số liệu demo | Alt VI đề xuất | Alt EN đề xuất |
| --- | --- | --- | --- | --- | --- |
| [p46-danh-sach-nguoi-dung.webp](../assets/unify-crm/p46-danh-sach-nguoi-dung.webp) | 46 · Danh sách người dùng với bộ lọc Role, Profile, Nhóm và Trạng thái | Avatar và thông báo `(3400, 291, 3527, 358)`. Ở 10 dòng đang hiển thị, hai dải `x=1915–2170` và `x=2283–2505` lần lượt che avatar và định danh trong cột Họ tên, rồi email trong cột Email. Vùng che theo từng dòng từ `y=682` đến `y=1494`, giữ tên các cột. | Có, giữ `44 / 44 người dùng`. Gắn nhãn “Dữ liệu minh hoạ”. | Danh sách người dùng Unify CRM với bộ lọc vai trò, profile, nhóm và trạng thái. | Unify CRM user list with filters for role, profile, group, and status. |
| [p47-loc-va-tiep-nhan-email.webp](../assets/unify-crm/p47-loc-va-tiep-nhan-email.webp) | 47 · Lọc và tiếp nhận của hộp thư, quy tắc, mặc định và công tắc nhận thư trả lời | Avatar và thông báo `(3400, 291, 3527, 358)`. | Có cấu hình minh họa với một quy tắc thử và trạng thái chưa có thư. “Khớp 7 ngày” và “8 thư mới nhất” là nhãn giao diện. Gắn nhãn “Dữ liệu minh hoạ”. | Cấu hình lọc và tiếp nhận email trong Unify CRM với danh sách quy tắc và công tắc nhận thư trả lời vào ticket. | Unify CRM email intake settings with a rule list and a toggle for accepting replies to existing tickets. |
| [p49-ket-noi-tong-dai.webp](../assets/unify-crm/p49-ket-noi-tong-dai.webp) | 49 · Cài đặt Tổng đài (Voice), trạng thái chưa kết nối | Avatar và thông báo `(3400, 291, 3527, 358)`. | Không có số liệu demo. Ảnh minh họa trạng thái chưa kết nối. | Màn hình Tổng đài của Unify CRM ở trạng thái chưa kết nối, với nút Thêm kết nối. | Unify CRM voice settings showing the disconnected state and the Add connection button. |

## Tóm tắt phần

- Form 1 định nghĩa cấu hình nghiệp vụ và vai trò, profile, nhóm. Form 2 dùng tên từ Form 1 để thiết lập người dùng và kênh theo từng môi trường.
- Màn hình người dùng có bộ lọc vai trò, profile, nhóm và trạng thái. Slide mô tả cách khóa tài khoản và chuyển bản ghi khi ngừng sử dụng tài khoản.
- Cấu hình hộp thư gồm thư vào/ra, người phụ trách, hàng đợi, OAuth cho Microsoft 365 và Google, ánh xạ trường, nhận diện khách, tự tạo ticket và nhật ký.
- Tiếp nhận email xét theo thứ tự và dùng kết quả của quy tắc đầu tiên khớp. Có kết quả mặc định và công tắc để nhận thư trả lời vào luồng đã có ticket.
- Kết nối tổng đài dùng ánh xạ agent, máy lẻ và người dùng CRM để hiển thị popup. Đầu số và IVR quyết định nhóm nhận cuộc gọi và popup được hiển thị.
- Khảo sát gọi ra cần chốt xác nhận trước khi gọi, DNC và ngoại lệ, ghi nhận sau cuộc gọi, liên kết bản ghi và nhận diện khách theo số điện thoại.
- Khảo sát chat cần chốt kênh/nền tảng, tạo liên hệ, ánh xạ trạng thái và agent, cách lưu hội thoại, giờ trực và ngoài giờ.
- Cấu hình nghiệp vụ chuyển từ UAT lên Production sau nghiệm thu. Người có quyền nhập thông tin đăng nhập riêng trên màn hình của từng môi trường.

## Câu hỏi/không chắc

- Trang 47 hiển thị kết quả mẫu “Tương tác + Liên hệ”. Trang 48 gọi một kết quả là “Chỉ ghi nhận liên hệ”. Cần xác nhận cách gọi và hành vi chính xác của lựa chọn Liên hệ trong giao diện hiện tại.
- Cần xác nhận phạm vi của “một kết nối tổng đài” và “một cấu hình chat” trên mỗi hệ thống CRM trước khi mô tả giới hạn triển khai.
- Cần xác nhận các tùy chọn gọi ra, AD/SSO, API/CTI hoặc kênh chat nào đã có trong phiên bản công bố. Trang 50, 54 và 55 trình bày chúng dưới dạng câu hỏi khảo sát.
- Chú thích trang 47 dẫn vào Email › Hộp thư, còn mục được tô sáng ở thanh điều hướng trong ảnh là “Tổng đài (Voice)”. Cần xác nhận cách gọi đường dẫn nếu dùng ảnh làm hướng dẫn điều hướng.
