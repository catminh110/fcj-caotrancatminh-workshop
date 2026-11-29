---

title: "Kiến trúc và luồng dữ liệu"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.3. </b> "

---

## Sơ đồ kiến trúc AUREL

![Kiến trúc website AUREL trên AWS Singapore](/images/5-Workshop/aurel-architecture.jpg)

![Sơ đồ kiến trúc chi tiết AUREL trên AWS Singapore](/images/5-Workshop/aurel-architecture-detail.png)

Tệp nguồn sơ đồ: [Tải kiến trúc XML nộp nhóm](/files/5-Workshop/architecture/AUREL-Architecture.xml) · [Tải bản gốc .drawio](/files/5-Workshop/architecture/AUREL-Architecture.drawio).

Trên sơ đồ, luồng 1 và 2 phục vụ giao diện từ AWS Amplify Hosting và xác thực quản trị qua Amazon Cognito. Luồng 3 và 4 đưa API công khai thẳng tới API Gateway HTTP API, còn yêu cầu quản trị đi qua Next.js BFF và JWT Authorizer tới AWS Lambda (dùng IAM Execution Role). Luồng 5 đến 7 nối Lambda với Amazon DynamoDB, Amazon SES và Amazon S3 Media riêng tư; Amazon CloudWatch thu thập log và số liệu giám sát như trình bày ở [Mục 5.9](../5.9-operations/).

## Luồng khách (Public Flow)

1. Trình duyệt tải HTML, JavaScript, ảnh WebP và font self-hosted từ Amplify Hosting qua HTTPS.
2. `GET /menu` gọi thẳng API Gateway. Lambda truy vấn partition `menu` trong DynamoDB và trả danh sách các món đang phục vụ (`available = true`).
3. `POST /reservations` kiểm tra schema bằng Zod, xác nhận consent, kiểm tra trường honeypot, giới hạn tần suất theo IP/email và kiểm tra ngày giờ hợp lệ theo giờ Việt Nam.
4. DynamoDB chạy giao dịch có điều kiện (`TransactWriteItems`) để ghi yêu cầu đặt bàn và tăng bộ đếm `seats` trong cùng khung giờ (tối đa 24 khách/slot). Gửi lại cùng `requestId` (UUID) sẽ nhận lại mã yêu cầu cũ mà không tăng thêm số khách.
5. Sau khi transaction thành công, Lambda thử gửi email xác nhận tiếp nhận qua Amazon SES. Nếu gửi mail lỗi, yêu cầu đặt bàn vẫn được lưu lại để nhân viên xem trên trang admin. Vì SES đang ở chế độ sandbox, email chỉ gửi được tới địa chỉ hoặc tên miền đã verify và SES mailbox simulator.
6. `POST /contact` lưu lời nhắn liên hệ vào DynamoDB; public API không có đường đọc dữ liệu khách hàng.

## Luồng quản trị và Media S3 riêng tư

Trình duyệt gửi thông tin đăng nhập qua HTTPS tới Next.js BFF (`/api/admin/login`). BFF gọi Cognito `USER_PASSWORD_AUTH` và giữ access token trong cookie `HttpOnly`, `Secure` (trên production), `SameSite=Strict`. Khi gọi API `/admin/*`, BFF đính kèm token trong header `Authorization`. JWT Authorizer của API Gateway kiểm tra chữ ký JWKS, issuer, client ID và hạn token; Lambda kiểm tra tiếp `token_use=access` và nhóm `admin`.

Khi admin tải ảnh món ăn (JPEG, PNG hoặc WebP tối đa `2 MB`), Lambda kiểm tra định dạng/kích thước, ghi thẳng vào tiền tố `menu-images/` trên bucket S3 Media riêng tư và cập nhật phiên bản ảnh trong DynamoDB. Khi khách xem thực đơn, Lambda kiểm tra món đang hiển thị và cấp S3 Presigned GET URL có thời hạn ngắn.

Đường dẫn thử nghiệm `/admin/media` hỗ trợ tạo Presigned PUT URL (`120s`) và Presigned GET URL (`900s`); các tệp thử trong tiền tố `uploads/` tự xóa sau 30 ngày theo Lifecycle rule. Bucket S3 bật cả 4 cấu hình Block Public Access và chặn mọi kết nối không dùng HTTPS (`aws:SecureTransport: false`).

## Mô hình dữ liệu DynamoDB Single-Table

| `pk` | `sk` | Nội dung và quy tắc truy cập |
| --- | --- | --- |
| `menu` | `<dishId>` | Thông tin món ăn (`MenuItem`); public query chỉ trả món đang phục vụ |
| `reservations` | `<UUID>` | Yêu cầu đặt bàn và trạng thái (`pending`/`confirmed`/`cancelled`); chỉ `admin` đọc/sửa |
| `contacts` | `<UUID>` | Lời nhắn từ form liên hệ; chỉ `admin` đọc |
| `slots` | `YYYY-MM-DD#HH:mm` | Bộ đếm `seats` theo khung giờ; cập nhật có điều kiện tối đa 24 khách |
| `limits` | `<hash>#<time-bucket>` | Bộ đếm rate limiting (`30 req/IP/15m`, `5 req/email/15m`) dùng TTL `expires` |

Bảng bật mã hóa mặc định (SSE), Point-in-Time Recovery (PITR) và tính phí On-Demand (`PAY_PER_REQUEST`).

## Căn cứ lựa chọn dịch vụ AWS

| Dịch vụ | Lý do lựa chọn | Đánh đổi |
| --- | --- | --- |
| Amplify Hosting | Có sẵn HTTPS, CDN, hỗ trợ Next.js SSR (`WEB_COMPUTE`) và build từ Git | Phụ thuộc quota build/SSR và băng thông phân phối của Amplify |
| API Gateway HTTP API | Hỗ trợ JWT Authorizer, CORS, throttling, chi phí thấp | Không gắn trực tiếp AWS WAF như REST API |
| AWS Lambda | Tự co giãn theo tải, chạy `Node.js 22` trên `arm64`, không quản lý server | Có cold start, timeout và chia sẻ quota concurrency |
| Amazon DynamoDB | Hỗ trợ Transaction có điều kiện, On-Demand, PITR và TTL tích hợp | Phải thiết kế theo access pattern, không join kiểu SQL |
| Amazon Cognito | Quản lý user pool, nhóm `admin` và phát hành JWT chuẩn | Phải tự viết UI xử lý challenge nếu bật MFA |
| Amazon S3 | Lưu ảnh riêng tư, cấp Presigned URL và dọn rác tự động qua Lifecycle | Presigned URL có hiệu lực như bearer token đến khi hết hạn |
| Amazon SES | Gọi trực tiếp qua AWS SDK, trả phí theo số thư gửi | Cần rời sandbox để gửi tới mọi địa chỉ khách hàng |
| Amazon CloudWatch | Gom logs, metrics, dashboard và cảnh báo vào một nơi | Cần tự gắn SNS subscription nếu muốn nhận email cảnh báo |
| CodeCommit / CFN-SAM | Lưu mã nguồn riêng tư và quản lý hạ tầng tái lập bằng code | Cần quy trình chạy riêng cho `aws cloudformation package/deploy` |

Nhóm mình chọn không đặt Lambda trong VPC tùy chỉnh vì mọi dịch vụ đều là managed services vùng (`ap-southeast-1`) gọi qua service endpoints công khai bảo vệ bằng TLS và IAM/JWT, không có RDS hay tài nguyên nằm trong private subnet. Đặt Lambda vào VPC chỉ để làm sơ đồ phức tạp hơn sẽ tốn thêm tiền NAT Gateway và VPC Endpoints mà không giải quyết nhu cầu mạng nào.

## Luồng triển khai và phương án mở rộng

Push mã nguồn lên nhánh `main` (GitHub hoặc CodeCommit) sẽ kích hoạt Amplify Build triển khai frontend và BFF. Hạ tầng backend cập nhật riêng qua AWS CLI / SAM / CloudFormation cùng S3 Artifacts Bucket.

Về hướng mở rộng chưa triển khai, có thể tách luồng gửi email bằng Outbox Pattern, DynamoDB Streams, Amazon SQS và DLQ để thử lại khi SES gặp lỗi tạm thời, và cân nhắc chuyển sang API Gateway REST API nếu cần gắn AWS WAF.

![Kiến trúc đề xuất mở rộng, chưa triển khai](/images/5-Workshop/aurel-proposed-evolution.png)

## Tài liệu tham khảo
- [Choose between REST APIs and HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html)
- [Controlling access to HTTP APIs with JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html)
- [Amazon DynamoDB Transactions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transactions.html)
