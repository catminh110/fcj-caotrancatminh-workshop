---

title: "Bảo mật và Well-Architected"
date: 2026-01-01
weight: 7
chapter: false
pre: " <b> 5.7. </b> "

---

## Danh tính và phân quyền

Khách dùng các route công khai để xem thực đơn, ảnh món đang phục vụ, gửi đặt bàn và gửi liên hệ. Quản trị viên phải có access token còn hạn, đúng issuer/client ID và thuộc nhóm `admin` trong Cognito.

Access token nằm trong cookie `HttpOnly`, `Secure` (trên production), `SameSite=Strict`, kết hợp kiểm tra `Origin` cho các yêu cầu thay đổi dữ liệu qua BFF; token không lưu trong `localStorage`. Khi đăng xuất, BFF gọi `GlobalSignOut` phía Cognito, nhưng JWT đã phát hành trước đó vẫn hợp lệ tại API Gateway tới khi hết hạn (`1 giờ`), nên không tuyên bố thu hồi tức thì. Cognito hiện đặt MFA ở trạng thái OFF vì giao diện chưa xử lý bước challenge; không bật `MFA REQUIRED` trước khi hoàn thiện màn hình nhập mã TOTP.

## Rà soát IAM Runtime (Least Privilege)

IAM Execution Role của Lambda chỉ truy cập đúng bảng DynamoDB của dự án, hai tiền tố `uploads/*` và `menu-images/*` trên S3 Media Bucket và đúng SES identity đã cấu hình.

Template SAM hiện dùng managed policy `DynamoDBCrudPolicy`, cấp nhiều action hơn mức runtime thực tế dùng. Khi rà soát theo nguyên tắc Least Privilege, nhóm mình khuyên nên thu hẹp lại thành inline policy chỉ gồm 5 action cho CRUD và `TransactWriteItems` trên đúng Table ARN như sau:

```json
{
  "Effect": "Allow",
  "Action": [
    "dynamodb:Query",
    "dynamodb:GetItem",
    "dynamodb:PutItem",
    "dynamodb:DeleteItem",
    "dynamodb:UpdateItem"
  ],
  "Resource": "arn:aws:dynamodb:ap-southeast-1:ACCOUNT_ID:table/YOUR_TABLE_NAME"
}
```

`TransactWriteItems` được cấp quyền qua 5 action thành phần ở trên, không thêm tên action không tồn tại; đồng thời cần tách riêng IAM role triển khai khỏi IAM role runtime.

## Bảo mật dữ liệu và mạng

Amazon S3 bật cả 4 cờ Block Public Access, mã hóa SSE-S3 (`AES256`), `BucketOwnerEnforced` và Bucket Policy chặn mọi yêu cầu non-TLS (`aws:SecureTransport: false`). URL ký sẵn có hiệu lực như bearer token đến khi hết hạn nên không ghi vào log hay báo cáo.

Amazon DynamoDB bật mã hóa SSE và Point-in-Time Recovery (PITR), không có mật khẩu database công khai. Toàn bộ cấu hình đi qua biến môi trường hoặc IAM Role; log API chỉ ghi metadata (`requestId`, `routeKey`, `status`, `latency`), không ghi body form, email, số điện thoại, `Cookie` hay header `Authorization`.

## Đối chiếu 6 trụ cột AWS Well-Architected Framework

| Trụ cột | Áp dụng hiện tại trong AUREL | Hạn chế và hướng cải tiến |
| --- | --- | --- |
| Operational Excellence | IaC (SAM/CFN), CI/CD, unit/smoke tests, CloudWatch logs và runbook | Chuẩn hóa quy trình rollback và các đợt phát hành nhỏ có kiểm chứng |
| Security | Cognito, JWT, nhóm `admin`, cookie `HttpOnly`, S3 riêng tư, không hard-code key | Bật MFA TOTP, bỏ thao tác deploy bằng root, thu hẹp IAM DynamoDB |
| Reliability | DynamoDB Transaction, PITR, dùng dịch vụ managed | Thêm Outbox/SQS/DLQ cho email, diễn tập restore PITR |
| Performance Efficiency | Ảnh WebP, self-hosted fonts, Lambda `arm64`, DynamoDB Query | Thực hiện load-test thực tế và phân trang API trang `/admin` |
| Cost Optimization | DynamoDB On-Demand, S3 Lifecycle 30 ngày, Log retention 14 ngày | Bật AWS Budget Alert và đối chiếu tiêu thụ thực tế hằng tháng |
| Sustainability | Compute serverless theo nhu cầu, nén WebP và giảm byte truyền tải | Theo dõi traffic định kỳ và dọn tài nguyên không dùng |

## Thiết kế hỗ trợ MFA cho quản trị (Đề xuất)

1. BFF nhận challenge từ Cognito và giữ phiên challenge ngắn hạn phía server; UI hiển thị bước nhập mã TOTP hoặc đăng ký authenticator.
2. BFF gửi mã xác thực qua `RespondToAuthChallenge` và chỉ tạo cookie phiên quản trị sau khi Cognito trả access token hợp lệ.
3. Kiểm thử đủ các ca: mã đúng, mã sai, phiên hết hạn và mất thiết bị trên user pool lab trước khi bắt buộc MFA.

## Tài liệu tham khảo
- [AWS IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [Service Authorization Reference: Amazon DynamoDB](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazondynamodb.html)
- [Amazon Cognito: RespondToAuthChallenge API](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_RespondToAuthChallenge.html)
