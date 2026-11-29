---

title: "Worklog Tuần 9"
date: 2026-01-01
weight: 9
chapter: false
pre: " <b> 1.9. </b> "

---

## 1. Mục tiêu tuần
- Đóng gói ứng dụng cho môi trường production và viết các script hỗ trợ triển khai tự động.
- Triển khai backend lên AWS bằng **AWS SAM** (`ap-southeast-1`) và đưa frontend lên **AWS Amplify Hosting**.

## 2. Công việc triển khai

| Thứ | Công việc triển khai | Ngày bắt đầu (DD/MM/YYYY) | Ngày hoàn thành (DD/MM/YYYY) | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Thứ 2 | Viết các script vận hành: đóng gói bundle Lambda (`scripts/build-lambda.mjs`), nạp 100 món ăn lên DynamoDB (`scripts/seed-aws.mjs`) và tạo admin Cognito (`scripts/create-admin.mjs`) | 09/11/2026 | 09/11/2026 | [DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) |
| Thứ 3 | - Lên văn phòng AWS, check-in/check-out đúng giờ<br>- Cùng nhóm mình chạy `sam validate`, `sam build` và `sam deploy --guided` để triển khai stack `aurel-backend` lên region `ap-southeast-1` | 10/11/2026 | 10/11/2026 | [AWS SAM Documentation](https://docs.aws.amazon.com/serverless-application-model/) |
| Thứ 4 | - Đóng gói bản phát hành của dự án (`Package AUREL restaurant for production deployment`)<br>- Hoàn thiện cấu hình build `amplify.yml` và template `infra/amplify.yaml` | 11/11/2026 | 11/11/2026 | [AWS Amplify Hosting Docs](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html) |
| Thứ 5 | - Kết nối repository với **AWS Amplify Hosting**, cấu hình biến môi trường SSR (`scripts/amplify-env.mjs`)<br>- Cập nhật lại `FrontendOrigin` cho CORS của API Gateway và S3 | 12/11/2026 | 12/11/2026 | [AUREL Live Demo](https://main.d2rkhtb7c0k5r7.amplifyapp.com/) |
| Thứ 6 | - Kiểm tra hoạt động thực tế của hệ thống trên domain Amplify<br>- Thứ 7 (`14/11/2026`): Lên văn phòng AWS check-in, tham dự **FCAJ x FPTU Cloud Mastery #1: AI From Scratch** và review tiến độ cùng nhóm | 13/11/2026 | 14/11/2026 | [AUREL Live Demo](https://main.d2rkhtb7c0k5r7.amplifyapp.com/) |

## 3. Kết quả đạt được
- Triển khai thành công toàn bộ backend Serverless (`aurel-backend`) lên AWS region `ap-southeast-1` bằng AWS SAM và nạp dữ liệu mẫu 100 món lên DynamoDB.
- Đưa frontend Next.js lên **AWS Amplify Hosting** thành công kèm cấu hình biến môi trường SSR và CORS đồng bộ.
- Tham dự **FCAJ x FPTU Cloud Mastery #1 (AI From Scratch)** và hoàn thành buổi review tiến độ trực tiếp tại văn phòng AWS vào Thứ 7 (`14/11/2026`).
