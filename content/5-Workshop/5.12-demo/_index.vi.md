---

title: "Demo và minh chứng"
date: 2026-01-01
weight: 12
chapter: false
pre: " <b> 5.12. </b> "

---

## Sản phẩm chạy thực tế (Live Demo)

- Website khách hàng: [https://main.d2rkhtb7c0k5r7.amplifyapp.com](https://main.d2rkhtb7c0k5r7.amplifyapp.com)
- Cổng quản trị Admin: [https://main.d2rkhtb7c0k5r7.amplifyapp.com/admin](https://main.d2rkhtb7c0k5r7.amplifyapp.com/admin)
- Mã nguồn ứng dụng: [github.com/ndthuy21/aurel-restaurant](https://github.com/ndthuy21/aurel-restaurant)

> Vì lý do bảo mật nên nhóm mình không công khai mật khẩu admin trong tài liệu báo cáo. Thực đơn, giá món và địa chỉ nhà hàng đều là dữ liệu minh họa nên bạn đừng nhập thông tin cá nhân thật khi thử bản demo nhé.

## Video Demo Nhóm FantasticFive

<iframe src="https://www.youtube.com/embed/_Dpp0RJAG_w" title="Dự án AWS Nhóm FantasticFive - AUREL demo" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" style="display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:4px"></iframe>

Liên kết YouTube: [Dự án AWS Nhóm FantasticFive (4 phút 21 giây)](https://youtu.be/_Dpp0RJAG_w), quay các trang khách hàng, biểu mẫu liên hệ/đặt bàn và màn hình quản trị thực đơn AUREL.

## Kịch bản trình bày Demo (8 đến 11 phút)

| Thời lượng | Nội dung trình bày | Thông điệp và minh chứng |
| --- | --- | --- |
| `1 phút` | Nêu bài toán và mở sơ đồ kiến trúc | Ranh giới khách/admin và lý do chọn Serverless |
| `1 phút` | Trang Thực đơn: tìm `"pho"`, lọc nhóm, phân trang | `100` món từ API Gateway/DynamoDB, không hard-code trên trang |
| `1 phút` | Form đặt bàn và thử body không hợp lệ | Validate cả phía backend (Zod) và API Gateway |
| `2 phút` | Gửi đặt bàn lab và đăng nhập `/admin` | UUID chống trùng, trạng thái `pending`, xác nhận và lưu bền vững |
| `1 phút` | Thêm/sửa món và tải ảnh lên S3 riêng tư | Kiểm tra xem trước ảnh, lưu DB và cấp Presigned GET URL |
| `1 phút` | Mở Amazon CloudWatch | Request count, `4xx`/`5xx`, log metadata và 4 alarms |
| `1 phút` | COST và quy trình Clean Up | Kịch bản tải, AWS Pricing Calculator, tài nguyên `Retain` |
| `1 đến 3 phút` | Hỏi đáp kỹ thuật | SES sandbox, MFA roadmap, Lambda quota, DynamoDB transaction |

## Ảnh chụp và tệp bằng chứng kiểm thử

![Trang chủ AUREL đang chạy trên AWS Amplify](/images/5-Workshop/demo-homepage.png)

- [Tóm tắt triển khai và commit (`deployment-summary.json`)](/files/5-Workshop/evidence/deployment-summary.json)
- [15 kiểm tra HTTP trên live demo (`live-http-checks.json`)](/files/5-Workshop/evidence/live-http-checks.json)
- [14 kiểm tra backend AWS (`backend-checks.json`)](/files/5-Workshop/evidence/backend-checks.json)
- [Kiểm tra thực đơn 100 món (`menu-checks.json`)](/files/5-Workshop/evidence/menu-checks.json)
- [Kiểm tra trang không gian (`gallery-checks.json`)](/files/5-Workshop/evidence/gallery-checks.json)
- [Bằng chứng giám sát CloudWatch (`monitoring.json`)](/files/5-Workshop/evidence/monitoring.json)
- [Kiểm tra liên kết video demo (`youtube-demo-check.json`)](/files/5-Workshop/evidence/youtube-demo-check.json)
