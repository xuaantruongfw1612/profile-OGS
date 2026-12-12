
# Profile OGS

Giao diện cá nhân hóa dành cho Online Go Server (OGS), lấy cảm hứng từ bố cục Facebook và lịch hoạt động GitHub.

[English](./README.md) | **Tiếng Việt**

![Version](https://img.shields.io/badge/Version-5.8-0969da?style=flat-square)
![CSS](https://img.shields.io/badge/CSS-1572B6?style=flat-square&logo=css3&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Languages](https://img.shields.io/badge/Languages-32-blue?style=flat-square)
![Theme](https://img.shields.io/badge/Theme-Light_%26_Dark-8b5cf6?style=flat-square)
![Daily Wallpaper](https://img.shields.io/badge/Wallpaper-Daily-22c55e?style=flat-square)

[Trang cá nhân](https://online-go.com/user/view/2013582) · [Lịch hoạt động](https://xuaantruongfw1612.github.io/profile-OGS/public-stats/calendar.html)

## Giới thiệu

Profile OGS là dự án cá nhân hóa giao diện Online Go Server, hướng đến một trang hồ sơ hiện đại, đẹp mắt và dễ sử dụng, đồng thời giữ nguyên các chức năng gốc.

Dự án kết hợp CSS, Python, GitHub Actions và GitHub Pages để tạo giao diện tùy chỉnh, ảnh bìa tự thay đổi hằng ngày và lịch hoạt động tự cập nhật.

Người xem không cần cài đặt extension nếu bật giao diện tùy chỉnh trên OGS.

## Tính năng

### Giao diện cá nhân

- Bố cục lấy cảm hứng từ Facebook.
- Hỗ trợ ảnh bìa động.
- Viền RGB nhiều màu chạy liên tục.
- Hiệu ứng ánh sáng nền Ambient RGB.
- Avatar hình tròn có thể tùy chỉnh.
- Tên, rank và quốc gia được bố trí gọn gàng.
- Nút liên kết Facebook riêng.
- Tương thích máy tính, tablet và điện thoại.
- Hỗ trợ giao diện sáng và tối.
- Hỗ trợ thiết lập giảm chuyển động.

### Ảnh bìa tự động

- Tự động thay đổi ảnh bìa mỗi ngày.
- Lên lịch cập nhật lúc 00:00 giờ Việt Nam.
- Hỗ trợ ảnh tĩnh và ảnh động.
- Hỗ trợ JPG, JPEG, PNG, GIF, WebP, AVIF và APNG.
- Tự động tìm ảnh trong thư mục wallpapers.
- Luân phiên ảnh theo thứ tự tên file.
- Chạy lại trong cùng ngày không đổi ảnh nếu kho ảnh không thay đổi.
- Tự tạo ảnh tĩnh dự phòng cho ảnh động.
- Giữ nguyên hiệu ứng RGB và Ambient.
- Không ghi đè stylesheet gốc trong repository.

### Biểu đồ và lịch sử trận đấu

- Tùy chỉnh màu biểu đồ xếp hạng.
- Phân biệt kết quả bằng bốn màu:
  - Thắng đối thủ mạnh hơn.
  - Thắng đối thủ yếu hơn.
  - Thua đối thủ mạnh hơn.
  - Thua đối thủ yếu hơn.
- Tùy chỉnh độ đậm màu kết quả.
- Tiêu đề các mục nằm bên trong khung.
- Giữ nguyên chức năng gốc của OGS.

### Lịch hoạt động

- Thiết kế giống Contribution Calendar của GitHub.
- Hiển thị số ván hoàn thành theo từng ngày.
- Hỗ trợ lịch hoạt động nhiều năm.
- Danh sách chọn năm nằm bên phải.
- Tự động ẩn những năm không hoạt động.
- Di chuột để xem ngày và số ván đấu.
- Năm mức màu theo số lượng ván.
- Thống kê cả ván xếp hạng và không xếp hạng.
- Loại bỏ các ván bị hủy.
- Hỗ trợ năm nhuận.
- Trang lịch hoạt động độc lập trên GitHub Pages.

### Đa ngôn ngữ

Module dịch cung cấp bản dịch cho 32 ngôn ngữ của OGS.

Tiếng Anh được sử dụng mặc định nếu ngôn ngữ của người xem không được hỗ trợ.

Các nội dung được dịch:

- Tiêu đề lịch hoạt động.
- Tên tháng và thứ trong tuần.
- Số lượng ván đấu.
- Thông tin khi di chuột.
- Chú thích màu.
- Liên kết mở lịch.

Cần cài Babel và bật bước chạy `ogs_i18n.py` trong workflow để kích hoạt tính năng này.

## Tự động cập nhật

Lịch hoạt động lấy dữ liệu lịch sử đấu công khai từ API OGS.

Ảnh bìa và lịch hoạt động được cập nhật thông qua cùng một workflow GitHub Actions.

| Thiết lập | Giá trị |
| --- | --- |
| Tần suất | Hằng ngày |
| Giờ UTC | 17:00 |
| Giờ Việt Nam (UTC+7) | 00:00 |
| Cập nhật lịch hoạt động | Tự động |
| Thay đổi ảnh bìa | Tự động |
| Cập nhật thủ công | Có |
| Cập nhật khi push | Có |
| Cần VPS | Không |
| Cần API token riêng | Không |
| Hosting | GitHub Pages |

Biểu thức cron:

    0 17 * * *

GitHub Actions có thể bắt đầu muộn hơn thời gian đã lên lịch do tải hệ thống.

GitHub Actions và GitHub Pages có thể sử dụng miễn phí với repository Public đủ điều kiện.

Không cần bật máy tính liên tục.

## Cấu trúc dự án

    profile-OGS/
    ├── .github/
    │   └── workflows/
    │       └── go-journey.yml
    ├── scripts/
    │   ├── ogs_activity.py
    │   ├── ogs_i18n.py
    │   └── ogs_wallpaper.py
    ├── wallpapers/
    │   └── daily/
    ├── style.css
    ├── README.md
    └── README-VI.md

Các file được tự động tạo:

    public-stats/
    ├── activity.css
    ├── calendar.html
    ├── about.txt
    └── daily-cover-preview.webp

File ảnh tĩnh dự phòng chỉ được tạo khi ảnh bìa được chọn là ảnh động.

## Hướng dẫn cài đặt

1. Fork repository này.
2. Thay ID OGS `2013582` bằng ID tài khoản của bạn trong các file liên quan.
3. Cập nhật đường dẫn GitHub Pages và selector profile.
4. Thay đổi các liên kết mạng xã hội.
5. Thêm kho ảnh bìa của bạn.
6. Vào **Settings → Pages**.
7. Chọn **GitHub Actions** làm nguồn triển khai.
8. Bật và chạy workflow cập nhật hằng ngày.
9. Mở file `public-stats/about.txt` trên GitHub Pages.
10. Sao chép nội dung vào phần Giới thiệu trên OGS.
11. Lưu và tải lại trang cá nhân.

Đảm bảo không tắt tính năng giao diện tùy chỉnh của OGS.

## Quản lý ảnh bìa

Thêm ảnh vào thư mục:

    wallpapers/daily/
    ├── 01.webp
    ├── 02.jpg
    ├── 03.gif
    └── 04.png

Nếu thư mục `daily` không tồn tại, chương trình sẽ sử dụng các ảnh nằm trực tiếp trong thư mục `wallpapers/`.

Chương trình không quét ảnh trong các thư mục con khác.

| Định dạng | Hỗ trợ |
| --- | --- |
| JPG / JPEG | Có |
| PNG | Có |
| GIF | Có |
| WebP | Có |
| AVIF | Có |
| APNG | Có |

### Cơ chế luân phiên

- Ảnh được sắp xếp theo tên file.
- Mỗi ngày chọn một ảnh bìa.
- Sau khi hết danh sách sẽ quay lại ảnh đầu tiên.
- Nếu có 30 ảnh, chu kỳ sẽ lặp lại sau 30 ngày.
- Không lặp ảnh trong hai ngày liên tiếp nếu có ít nhất hai ảnh và danh sách không thay đổi.
- Thêm hoặc xóa ảnh có thể làm thay đổi thứ tự luân phiên.
- Nếu thư mục được chọn không chứa ảnh phù hợp, chương trình sẽ giữ ảnh bìa gốc.

Khuyến nghị sử dụng ảnh ngang có độ phân giải từ 1920 × 1080 để đảm bảo chất lượng hiển thị.

Chỉ sử dụng những hình ảnh mà bạn có quyền sử dụng.

## Tùy chỉnh

Các thông số chính nằm ở đầu file `style.css`.

| Thông số | Chức năng |
| --- | --- |
| `--cover-image` | Ảnh bìa tĩnh mặc định |
| `--cover-animated` | Ảnh bìa động mặc định |
| `--cover-height` | Chiều cao ảnh bìa |
| `--cover-position` | Vị trí ảnh bìa |
| `--cover-glow-speed` | Thời gian chạy một vòng RGB |
| `--cover-border-width` | Độ dày viền RGB |
| `--avatar-size` | Đường kính avatar |
| `--avatar-ring` | Độ dày viền avatar |
| `--avatar-overlap` | Độ chồng lên ảnh bìa |
| `--ambient-speed` | Tốc độ chuyển động nền |
| `--ambient-blue` | Ánh sáng xanh dương |
| `--ambient-purple` | Ánh sáng tím |
| `--ambient-teal` | Ánh sáng xanh ngọc |
| `--pd-gap` | Khoảng cách giữa các khung |
| `--pd-padding` | Khoảng cách bên trong khung |
| `--pd-radius` | Độ bo góc |
| `--result-win-stronger` | Thắng đối thủ mạnh hơn |
| `--result-win-weaker` | Thắng đối thủ yếu hơn |
| `--result-loss-stronger` | Thua đối thủ mạnh hơn |
| `--result-loss-weaker` | Thua đối thủ yếu hơn |
| `--rating-line` | Màu biểu đồ xếp hạng |

Các file cấu hình khác:

| File | Chức năng |
| --- | --- |
| `ogs_activity.py` | Tạo và tùy chỉnh lịch hoạt động |
| `ogs_i18n.py` | Nội dung bản dịch |
| `ogs_wallpaper.py` | Luân phiên ảnh bìa hằng ngày |
| `go-journey.yml` | Lịch cập nhật và triển khai |

Chương trình đổi ảnh chỉ chỉnh sửa bản sao `style.css` được xuất bản lên GitHub Pages, không thay đổi file gốc.

## Công nghệ sử dụng

- CSS3
- HTML & Markdown
- Python 3
- Pillow
- Babel (đa ngôn ngữ)
- OGS Public API
- GitHub Actions
- GitHub Pages

## Hạn chế

- Khuyến nghị sử dụng trình duyệt hiện đại.
- Cần bật giao diện tùy chỉnh trên OGS.
- Tương tác của lịch phụ thuộc vào giới hạn HTML và CSS của OGS.
- Nhận diện ngôn ngữ phụ thuộc vào cách OGS triển khai giao diện.
- Lịch hoạt động và ảnh bìa sử dụng múi giờ UTC+7.
- Workflow định kỳ có thể chạy chậm hoặc bị tắt khi repository lâu không hoạt động.
- Bộ nhớ đệm của trình duyệt có thể khiến ảnh bìa cập nhật chậm.
- Người xem có thể cần tải lại trang để thấy ảnh bìa mới.
- File ảnh bị lỗi có thể khiến quá trình tạo ảnh bìa thất bại.
- Có thể cần cập nhật CSS khi OGS thay đổi giao diện.

## Lịch sử cập nhật

### V5.8 — Daily Wallpaper

- Thêm tính năng tự đổi ảnh bìa mỗi ngày.
- Hỗ trợ ảnh tĩnh và ảnh động.
- Tự tạo ảnh tĩnh dự phòng cho ảnh động.
- Chuyển lịch cập nhật sang 00:00 giờ Việt Nam.

### V5.7 — Multilingual Calendar

- Bổ sung bản dịch cho 32 ngôn ngữ OGS.
- Sử dụng tiếng Anh làm ngôn ngữ mặc định.
- Dịch các tiêu đề, nhãn và tooltip trong lịch.

### V5.6 — GitHub Style Calendar

- Thiết kế lại lịch hoạt động theo GitHub.
- Thêm bộ chọn năm ở bên phải.
- Hiển thị một năm tại một thời điểm.

### V5.5 — Multi-Year Activity

- Hỗ trợ lịch hoạt động nhiều năm.
- Tự động ẩn năm không có hoạt động.
- Đưa tiêu đề các mục vào trong khung.

## Tác giả

**Xuân Trường**

- [GitHub](https://github.com/xuaantruongfw1612)
- [OGS](https://online-go.com/user/view/2013582)
- [Facebook](https://www.facebook.com/xuantruongfw1612/)

## Lưu ý bản quyền

Đây là dự án cá nhân không chính thức, không liên kết với Online Go Server, Facebook hoặc GitHub.

Hình ảnh, nhân vật và nội dung của bên thứ ba thuộc về các chủ sở hữu bản quyền tương ứng.

Dự án không can thiệp vào luật chơi, hệ thống ghép trận, điểm xếp hạng hay dữ liệu gốc của OGS.

---

<div align="center">

**Mỗi ván đấu là một bước tiến.**

Được tạo nên từ niềm đam mê cờ vây.

</div>
