---

title: "Worklog Tuần 8"
date: 2026-01-01
weight: 8
chapter: false
pre: " <b> 1.8. </b> "

---

## 1. Mục tiêu tuần
- Phát triển backend **AWS Lambda** và lớp lưu trữ **Amazon DynamoDB** (`DynamoStore`).
- Tích hợp xác thực quản trị với **Amazon Cognito**, gửi email thông báo qua **Amazon SES** và giám sát log bằng **Amazon CloudWatch**.

## 2. Công việc triển khai

| Thứ | Công việc triển khai | Ngày bắt đầu (DD/MM/YYYY) | Ngày hoàn thành (DD/MM/YYYY) | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Thứ 2 | - Viết lớp `DynamoStore` kết nối Amazon DynamoDB thực tế<br>- Xử lý đặt bàn có điều kiện chống vượt 24 khách/khung giờ và chống trùng lặp bằng UUID idempotency | 02/11/2026 | 02/11/2026 | [DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) |
| Thứ 3 | Xây dựng Lambda handler (`src/aws/handler.ts`) xử lý các public route (`GET /menu`, `POST /reservations`, `POST /contact`) và các route quản trị `/admin/*` | 03/11/2026 | 03/11/2026 | [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) |
| Thứ 4 | - Lên văn phòng AWS, check-in/check-out đúng giờ<br>- Họp nhóm tích hợp đăng nhập **Amazon Cognito** qua tầng BFF Next.js (`/api/admin/*`), lưu access token vào cookie `HttpOnly` và kiểm tra quyền nhóm `admin` | 04/11/2026 | 04/11/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |
| Thứ 5 | - Tích hợp **Amazon SES** vào Lambda để tự động gửi email thông báo tiếp nhận yêu cầu đặt bàn cho khách<br>- Xử lý ghi log lỗi an toàn mà không làm mất bản ghi đặt bàn đã lưu | 05/11/2026 | 05/11/2026 | [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/Welcome.html) |
| Thứ 6 | - Cấu hình giới hạn tần suất gọi API (Rate Limiting: 30 yêu cầu/IP/15 phút và 5 yêu cầu/email/15 phút)<br>- Kết hợp theo dõi log và chỉ số hoạt động trên **Amazon CloudWatch** | 06/11/2026 | 06/11/2026 | [Amazon CloudWatch Docs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) |

## 3. Kết quả đạt được
- Hoàn thành lớp `DynamoStore` và Lambda handler đáp ứng đầy đủ các API công khai lẫn API quản trị có kiểm soát nhóm `admin`.
- Tích hợp thành công xác thực Cognito qua BFF cookie `HttpOnly` và luồng gửi email xác nhận tiếp nhận đặt bàn qua Amazon SES.
- Bổ sung cơ chế chống spam bằng Rate Limiting kèm TTL và theo dõi log trên Amazon CloudWatch.
