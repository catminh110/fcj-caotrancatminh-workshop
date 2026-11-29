---

title: "Xử lý sự cố và bài học kỹ thuật"
date: 2026-01-01
weight: 13
chapter: false
pre: " <b> 5.13. </b> "

---

## Các vấn đề kỹ thuật nhóm mình đã gặp và cách xử lý

Trong lúc dựng và đưa AUREL lên AWS, nhóm mình gặp 8 vướng mắc thực tế sau:

| Tình huống | Nguyên nhân phân tích | Cách giải quyết và bằng chứng |
| --- | --- | --- |
| Lỗi hiển thị font trên Windows | Font hệ thống và ký tự đặc biệt có thể thiếu glyph tiếng Việt | Nhúng Noto Sans / Noto Serif bằng `next/font/local`, kiểm tra NFC/NFD và thay biểu tượng ký tự bằng SVG |
| Source ZIP bị lồng thư mục gốc | Amplify build không tìm thấy `package.json` ở thư mục root | Viết script `scripts/package-source.py` đóng gói sạch tệp ngay tại root |
| Reserved Concurrency `10` xung đột Quota `10` | AWS yêu cầu giữ tối thiểu dung lượng unreserved cho tài khoản | Bỏ `ReservedConcurrentExecutions`, giữ API Gateway throttling và ghi rõ giới hạn tài khoản |
| Lỗi CORS / BFF khi đổi domain | Public API (trình duyệt gọi thẳng) và BFF (`/api/admin/*`) kiểm tra origin khác nhau | Đồng bộ `FrontendOrigin` cho CORS API Gateway và S3 cùng `APP_ORIGIN`, sau đó rebuild SSR env |
| Giới hạn SES Sandbox | Gửi được mail test không đồng nghĩa gửi được cho mọi khách | Verify sender email, test với SES mailbox simulator, lưu DynamoDB trước khi gửi mail và ghi rõ sandbox |
| Commit tài liệu kích hoạt build ứng dụng | Amplify tự build theo nhánh `main` của repository app | Dừng job không cần thiết và tách website báo cáo Hugo sang repository riêng |
| Migration từ seed cũ lên 100 món | Không được ghi đè món ăn do người quản trị tự thêm/sửa | Backup dữ liệu trước và viết logic seed idempotent giữ nguyên món đã chỉnh sửa |
| Ảnh không gian tham khảo nhiều địa điểm | Nguy cơ gây hiểu nhầm về thương hiệu nhà hàng thật | Ghi chú rõ ảnh tư liệu/cảm hứng kèm nguồn và giấy phép trong `SPACE-PHOTO-CREDITS.md` |

## Bài học kỹ thuật mình và nhóm rút ra

Qua quá trình làm dự án AUREL, kiểm tra dọc theo đường đi dữ liệu (`Browser > BFF > API Gateway > Lambda > DynamoDB/S3/SES`) giúp nhóm mình xác định rất nhanh lỗi nằm ở phân quyền, CORS hay validate dữ liệu. Bên cạnh đó, build thành công hay HTTP `200` chưa đủ chứng minh transaction an toàn hay giao diện hiển thị tốt; tương tự, lỗi gửi mail SES không làm mất yêu cầu đặt bàn đã commit trong DynamoDB.

Về bảo mật và dọn tài nguyên, nguyên tắc Least Privilege đòi hỏi nhóm mình phải rà soát từng IAM action và Resource ARN thay vì chỉ dựa vào tên managed policy có sẵn. Thuộc tính `DeletionPolicy: Retain` bảo vệ dữ liệu khỏi thao tác xóa nhầm, nhưng người vận hành cần lập bảng kiểm kê và xóa thủ công khi kết thúc lab để không phát sinh phí tồn lưu.

## Lộ trình phát triển ưu tiên tiếp theo của nhóm mình

1. Chuyển toàn bộ thao tác triển khai sang IAM Identity Center hoặc Role tạm thời, thu hẹp IAM DynamoDB policy và bổ sung UI hỗ trợ MFA TOTP.
2. Gắn SNS email notifications cho CloudWatch Alarms và bật AWS Budgets cảnh báo chi tiêu.
3. Bổ sung Outbox Pattern, DynamoDB Streams, SQS và DLQ để thử lại việc gửi email bất đồng bộ khi SES gặp lỗi tạm thời.
4. Thêm phân trang API `/admin/*`, quy tắc hết hạn bản ghi `pending` và mô hình hóa bàn/thời lượng dùng bữa chồng lấn.
5. Chạy load test có kiểm soát (`5 req/s` đo `p95`), diễn tập khôi phục DynamoDB PITR và kiểm tra giao diện trực tiếp trên nhiều thiết bị Windows và di động.
