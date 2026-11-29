---

title: "Worklog Tuần 4"
date: 2026-01-01
weight: 4
chapter: false
pre: " <b> 1.4. </b> "

---

## 1. Mục tiêu tuần
- Tìm hiểu các dịch vụ tính toán trên AWS (Amazon EC2, ELB, Auto Scaling, AWS Lambda, API Gateway).
- Đánh giá lý do lựa chọn mô hình Serverless cho dự án AUREL và liệt kê đầy đủ luồng nghiệp vụ chức năng.

## 2. Công việc triển khai

| Thứ | Công việc triển khai | Ngày bắt đầu (DD/MM/YYYY) | Ngày hoàn thành (DD/MM/YYYY) | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Thứ 2 | - Lên văn phòng AWS, check-in/check-out đúng giờ<br>- Học Module 3 về Amazon EC2 (Instance Types, AMI, Key Pairs, Security Groups)<br>- Trao đổi cùng nhóm về việc chọn kiến trúc Serverless thay vì EC2 truyền thống cho dự án AUREL | 05/10/2026 | 05/10/2026 | [Lab 000004 - Amazon EC2](https://000004.awsstudygroup.com/) |
| Thứ 3 | - Thực hành khởi tạo EC2 Linux/Windows<br>- Kết nối SSH vào instance và cấu hình chạy web server tự động thông qua User Data | 06/10/2026 | 06/10/2026 | [EC2 User Data](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html) |
| Thứ 4 | - Tìm hiểu cơ chế cân bằng tải với Application Load Balancer (ALB)<br>- Học cách cấu hình Auto Scaling Group để tự động co giãn tài nguyên theo tải | 07/10/2026 | 07/10/2026 | [AWS Study Group YouTube](https://www.youtube.com/@AWSStudyGroup) |
| Thứ 5 | - Nghiên cứu **AWS Lambda** (Node.js 22 runtime) và **Amazon API Gateway (HTTP API)**<br>- Chuẩn bị nền tảng kiến trúc backend không máy chủ (Serverless) cho dự án AUREL | 08/10/2026 | 08/10/2026 | [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) |
| Thứ 6 | Liệt kê chi tiết các luồng nghiệp vụ của AUREL: xem thực đơn 100 món, không gian nhà hàng, đặt bàn, liên hệ và trang quản trị Admin | 09/10/2026 | 09/10/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |

## 3. Kết quả đạt được
- Thành thạo thao tác khởi tạo, kết nối và tự động hóa cấu hình trên Amazon EC2 cũng như hiểu rõ nguyên lý ALB và Auto Scaling.
- Xác định được ưu thế tối ưu chi phí và vận hành của AWS Lambda + API Gateway HTTP API cho quy mô dự án AUREL.
- Hoàn thiện danh sách đặc tả các luồng nghiệp vụ chính làm cơ sở thiết kế giao diện và API.
