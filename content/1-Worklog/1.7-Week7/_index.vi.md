---

title: "Worklog Tuần 7"
date: 2026-01-01
weight: 7
chapter: false
pre: " <b> 1.7. </b> "

---

## 1. Mục tiêu tuần
- Xây dựng các trang giao diện khách hàng của website **AUREL · Dining & Wine**.
- Tìm hiểu cơ chế xác thực người dùng với **Amazon Cognito**, JWT Authorizer trên API Gateway và hạ tầng mã hóa với **AWS SAM**.

## 2. Công việc triển khai

| Thứ | Công việc triển khai | Ngày bắt đầu (DD/MM/YYYY) | Ngày hoàn thành (DD/MM/YYYY) | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Thứ 2 | Phát triển trang chủ (`/`), trang giới thiệu (`/about`) và trang không gian nhà hàng (`/gallery`) tích hợp dialog lightbox phóng to ảnh | 26/10/2026 | 26/10/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |
| Thứ 3 | - Xây dựng trang thực đơn (`/menu`) đọc 100 món từ API<br>- Hỗ trợ tìm kiếm tên món có dấu/không dấu, lọc theo nhóm món, lọc món chay và phân trang 12 món/trang | 27/10/2026 | 27/10/2026 | [Next.js Documentation](https://nextjs.org/docs) |
| Thứ 4 | - Xây dựng form đặt bàn (`/reservation`) và form liên hệ (`/contact`)<br>- Áp dụng kiểm tra dữ liệu đầu vào (validation) bằng thư viện Zod | 28/10/2026 | 28/10/2026 | [Next.js Documentation](https://nextjs.org/docs) |
| Thứ 5 | - Tìm hiểu **Amazon Cognito User Pool** và luồng đăng nhập `USER_PASSWORD_AUTH`<br>- Nghiên cứu cơ chế xác thực JWT Authorizer trên Amazon API Gateway | 29/10/2026 | 29/10/2026 | [HTTP API JWT Authorizer](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) |
| Thứ 6 | - Tìm hiểu **AWS SAM (Serverless Application Model)**<br>- Bắt đầu viết file định nghĩa hạ tầng `infra/template.yaml` cho các tài nguyên backend | 30/10/2026 | 30/10/2026 | [AWS SAM Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html) |

## 3. Kết quả đạt được
- Hoàn thiện toàn bộ luồng giao diện phía khách hàng (`/`, `/about`, `/gallery`, `/menu`, `/reservation`, `/contact`) kèm validation với Zod.
- Nắm rõ quy trình xác thực giữa Next.js BFF, Amazon Cognito User Pool và JWT Authorizer của API Gateway HTTP API.
- Xây dựng được khung sườn đầu tiên của file template `infra/template.yaml` bằng AWS SAM.
