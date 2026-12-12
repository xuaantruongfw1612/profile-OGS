
# Profile OGS

Giao diện cá nhân hóa dành cho Online Go Server (OGS), lấy cảm hứng từ bố cục Facebook và lịch hoạt động GitHub.

[English](./README.md) | **Tiếng Việt**

![CSS](https://img.shields.io/badge/CSS-1572B6?style=flat-square&logo=css3&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Languages](https://img.shields.io/badge/Languages-32-blue?style=flat-square)
![Theme](https://img.shields.io/badge/Theme-Light_%26_Dark-8b5cf6?style=flat-square)

[Trang cá nhân](https://online-go.com/user/view/2013582) · [Lịch hoạt động](https://xuaantruongfw1612.github.io/profile-OGS/public-stats/calendar.html)

## Giới thiệu

Profile OGS là dự án cá nhân hóa giao diện Online Go Server, hướng đến một trang hồ sơ hiện đại, đẹp mắt và dễ sử dụng, đồng thời giữ nguyên các chức năng gốc.

Dự án sử dụng CSS, Python, GitHub Actions và GitHub Pages để tạo giao diện tùy chỉnh và lịch hoạt động tự cập nhật.

Người xem không cần cài đặt extension nếu bật giao diện tùy chỉnh trên OGS.

## Tính năng

### Giao diện cá nhân

- Bố cục lấy cảm hứng từ Facebook.
- Ảnh bìa động GIF hoặc WebP.
- Viền RGB nhiều màu chạy liên tục.
- Hiệu ứng ánh sáng nền Ambient RGB.
- Avatar hình tròn có thể tùy chỉnh.
- Tên, rank và quốc gia được bố trí gọn gàng.
- Nút liên kết Facebook riêng.
- Tương thích máy tính, tablet và điện thoại.
- Hỗ trợ giao diện sáng và tối.
- Hỗ trợ thiết lập giảm chuyển động.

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

Module dịch hỗ trợ 32 ngôn ngữ của OGS.

Tiếng Anh được sử dụng mặc định nếu ngôn ngữ của người xem không được hỗ trợ.

Các nội dung được dịch bao gồm tiêu đề, tên tháng, thứ trong tuần, số ván đấu, tooltip và chú thích màu.

Cần bật bước chạy `ogs_i18n.py` trong workflow để kích hoạt tính năng này.

## Tự động cập nhật

Lịch hoạt động lấy dữ liệu lịch sử đấu công khai từ API OGS.

| Thiết lập | Giá trị |
| --- | --- |
| Tần suất | Hằng ngày |
| Giờ UTC | 23:17 |
| Giờ Việt Nam | 06:17 |
| Cập nhật thủ công | Có |
| Cập nhật khi push | Có |
| Cần VPS | Không |
| Cần API token riêng | Không |
| Hosting | GitHub Pages |

GitHub Actions và GitHub Pages có thể sử dụng miễn phí với repository Public đủ điều kiện.

Không cần bật máy tính liên tục.

## Cấu trúc dự án

    profile-OGS/
    ├── .github/
    │   └── workflows/
    │       └── go-journey.yml
    ├── scripts/
    │   ├── ogs_activity.py
    │   └── ogs_i18n.py
    ├── wallpapers/
    ├── style.css
    ├── README.md
    └── README-VI.md

Các file được tự động tạo:

    public-stats/
    ├── activity.css
    ├── calendar.html
    └── about.txt

## Hướng dẫn cài đặt

1. Fork repository này.
2. Thay ID OGS `2013582` bằng ID tài khoản của bạn trong các file liên quan.
3. Cập nhật đường dẫn GitHub Pages và selector profile.
4. Vào **Settings → Pages**.
5. Chọn **GitHub Actions** làm nguồn triển khai.
6. Bật và chạy workflow lịch hoạt động.
7. Mở file `public-stats/about.txt` trên GitHub Pages.
8. Sao chép nội dung vào phần Giới thiệu trên OGS.
9. Lưu và tải lại trang cá nhân.

Đảm bảo không tắt tính năng giao diện tùy chỉnh của OGS.

## Tùy chỉnh

Các thông số chính nằm ở đầu file `style.css`.

| Thông số | Chức năng |
| --- | --- |
| `--cover-image` | Ảnh bìa tĩnh |
| `--cover-animated` | Ảnh bìa động |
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

- `ogs_activity.py`: Giao diện và màu lịch hoạt động.
- `ogs_i18n.py`: Nội dung bản dịch.
- `go-journey.yml`: Lịch cập nhật tự động.

## Công nghệ sử dụng

- CSS3
- HTML & Markdown
- Python 3
- Babel
- OGS Public API
- GitHub Actions
- GitHub Pages

## Hạn chế

- Khuyến nghị sử dụng trình duyệt hiện đại.
- Cần bật giao diện tùy chỉnh trên OGS.
- Tương tác của lịch phụ thuộc vào giới hạn HTML và CSS của OGS.
- Nhận diện ngôn ngữ phụ thuộc vào cách OGS triển khai giao diện.
- Lịch hoạt động sử dụng múi giờ UTC+7.
- Workflow định kỳ có thể chạy chậm hoặc bị tắt khi repository lâu không hoạt động.
- Có thể cần cập nhật CSS khi OGS thay đổi giao diện.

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
