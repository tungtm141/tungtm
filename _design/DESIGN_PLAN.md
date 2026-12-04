# Thiết kế trang chủ

Trang phục vụ lãnh đạo CSKH và IT trong ngân hàng, bảo hiểm và tài chính. Ưu tiên đọc lướt để nhận ra chuyên môn, tìm bài toán đang gặp, xem giải pháp và dự án tương ứng, rồi tìm cách liên hệ.

## Đánh giá và tham khảo

- Trước khi sửa, hero, dải logo và nội dung cùng nằm trên một nền xám. Chân dung và hai nút đứng khá rời nhau. Logo chạy liên tục khiến người đọc khó xem đủ các đơn vị trên màn hình nhỏ.
- Các section có nhịp nền và viền thẻ giống nhau. Chủ đề bài viết, bài toán và dự án cần điểm nhấn riêng để dễ phân biệt khi cuộn. Thanh giải pháp dàn dọc trên mobile làm phần chi tiết nằm xa tiêu đề, còn header cũ ẩn toàn bộ điều hướng.
- CXTT đặt lời giới thiệu chuyên môn và hành động liên hệ ngay ở đầu trang, sau đó tổ chức nội dung quanh vấn đề của lãnh đạo vận hành. Áp dụng bằng hero có chân dung, vai trò và hai hành động hiện có. [CXTT Consulting](https://cxtt.com.au/)
- Trang Financial Services của West Monroe chia nội dung thành các khối chuyên môn, dịch vụ và dự án, với bố cục ảnh–chữ xen kẽ. Áp dụng nhịp nền và kiểu thẻ riêng cho bài viết, bài toán và dự án. [West Monroe Financial Services](https://www.westmonroe.com/industries/financial-services)
- frog đặt hành động liên hệ cạnh phần giới thiệu dịch vụ và dùng các khối độc lập cho phương pháp, bài viết và dự án. Áp dụng để các phần trên trang có điểm bắt đầu rõ khi cuộn. [frog CX Strategy, Design & Performance](https://www.frog.co/services/customer-experience-design)

## Bảng màu dùng chung

| CSS variable | Sáng | Tối | Công dụng |
| --- | --- | --- | --- |
| `--bg` | `#F4F7FA` | `#0C1726` | Nền chính |
| `--surface` | `#FFFFFF` | `#132238` | Nền thẻ và section |
| `--surface-alt` | `#EAF4F3` | `#102C33` | Nền xen kẽ, nhóm giải pháp |
| `--ink` | `#10243A` | `#F1F6FC` | Tiêu đề, nội dung chính |
| `--muted` | `#455972` | `#B5C7DB` | Đoạn dẫn, chú thích |
| `--line` | `#C9D7E2` | `#344A61` | Viền phân cách |
| `--control-line` | `#75899F` | `#8198AF` | Viền điều khiển |
| `--signal` | `#09675F` | `#80E0CF` | Liên kết, trạng thái chọn, focus |
| `--signal-soft` | `#DDF2ED` | `#193E40` | Nền nhãn và ô nhấn |
| `--on-signal` | `#FFFFFF` | `#0C1726` | Chữ trên nền màu nhấn |
| `--feature-bg` | `#0D2038` | Như sáng | Nền navy của hero và khối liên hệ |
| `--feature-edge` | `#143E4B` | Như sáng | Mép gradient tĩnh của hero |
| `--feature-ink` | `#F5F9FF` | Như sáng | Chữ chính trên nền navy |
| `--feature-muted` | `#C9D9E8` | Như sáng | Chữ phụ trên nền navy |
| `--feature-line` | `#8AA4B6` | Như sáng | Viền điều khiển trên nền navy |
| `--feature-accent` | `#80E0CF` | Như sáng | Vai trò, tiêu điểm và CTA trên navy |

## Chữ, bố cục và chuyển động

- Be Vietnam Pro. `--type-display` 38–80 px, riêng mobile `--type-display-mobile` 32–44 px. `--type-heading` 27–46 px, `--type-card` 18–21 px, `--type-body` 16 px, `--type-small` 14 px. Dùng weight 700 cho tiêu đề, 600 cho nhãn/nút, line-height thân bài 1,65.
- Container tối đa `--wrap-width` 1.200 px, lề `--gutter` 18–32 px. Thang khoảng cách `--space-1` đến `--space-6` tương ứng 4, 8, 12, 16, 24 và 32 px. Section dùng `--section-space` 48–88 px.
- Thẻ nền `--surface`, viền 1 px, bo `--radius-card` 16 px và bóng `--shadow-card`. Bài viết dùng đường phân cách danh sách, bài toán dùng cạnh nhấn, dự án giữ logo và nhóm nhãn giải pháp. Hover dùng `--shadow-hover` trên liên kết dạng thẻ. Các nút cao tối thiểu 48 px, bo `--radius-control` 10 px, CTA nền mint và nút phụ viền sáng trong hero.
- Header desktop một hàng. Từ 760 px, tên và VI/EN ở hàng trên, các liên kết ở hàng cuộn ngang bên dưới. Logo chuyển sang dải tĩnh có thể cuộn ngang.
- `--motion-fast` 160 ms, `--motion-reveal` 360 ms. Section đi lên 8 px và tăng độ đục một lần khi vào khung nhìn. Nội dung có sẵn khi JavaScript tắt. Chế độ giảm chuyển động tắt hiệu ứng và cuộn mượt. Giữ tương phản chữ WCAG AA ở cả hai giao diện và focus rõ khi dùng bàn phím.

## Điểm chèn cho các job sau

| Comment HTML | Vị trí và cách tích hợp |
| --- | --- |
| `<!-- SLOT: hero-art -->` | Bên trong `.hero-visual`, sau chân dung. Hình trang trí đặt cạnh hoặc sau ảnh trong phạm vi cột phải, ẩn trên mobile nếu ảnh hưởng bố cục. Dùng `aria-hidden="true"` hoặc `alt=""`. |
| `<!-- SLOT: diagram-contact-center -->` | Trong `#giai-phap .diagram-slots`, sau panel. Chèn sơ đồ tương ứng tab `cc`. |
| `<!-- SLOT: diagram-crm -->` | Cùng cụm sơ đồ, tương ứng tab `crm`. |
| `<!-- SLOT: diagram-wfm -->` | Cùng cụm sơ đồ, tương ứng tab `wfm`. |
| `<!-- SLOT: icon-problem-contact-center -->`, `<!-- SLOT: icon-problem-crm -->`, `<!-- SLOT: icon-problem-campaign -->`, `<!-- SLOT: icon-problem-ai -->` | Đầu từng thẻ `.problem`, ngay trước H3. |
| `<!-- SLOT: icon-solution-contact-center -->`, `<!-- SLOT: icon-solution-crm -->`, `<!-- SLOT: icon-solution-wfm -->`, `<!-- SLOT: icon-solution-campaign -->`, `<!-- SLOT: icon-solution-ai -->`, `<!-- SLOT: icon-solution-integration -->`, `<!-- SLOT: icon-solution-support -->` | Bên trong từng `.node .dot`. Giữ các ký hiệu và tên tab hiện có khi tích hợp icon. |

Các slot hiện chỉ là điểm chèn và chưa chiếm chiều cao. Dùng `currentColor` cho icon nét 1,5–2 px, cùng hệ 20–24 px. Icon trang trí cần `aria-hidden="true"`. Sơ đồ dùng `--surface`, `--ink`, `--muted`, `--signal` và `--line`, mũi tên nhất quán, chữ hiển thị tối thiểu 14 px ở 360 px. Dùng bố cục dọc ở màn hình nhỏ hoặc sơ đồ responsive với `viewBox`. Nhãn mới dùng cặp `data-l="vi"` / `data-l="en"` và tương phản WCAG AA. Ưu tiên SVG dưới 15 KB mỗi file. Với sơ đồ đi theo tab, đặt bên ngoài `#detail` vì JS dựng lại nội dung panel khi chọn giải pháp hoặc đổi ngôn ngữ.
