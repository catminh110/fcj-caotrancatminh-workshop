---

title: "Worklog Tuần 3"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 1.3. </b> "

---

## 1. Mục tiêu tuần
- Tìm hiểu kiến thức mạng trên AWS (Amazon VPC, Subnets, Route Tables, IGW/NAT).
- Thực hành các bài Lab VPC và bảo mật mạng tầng biên.
- Cùng nhóm mình thảo luận và chốt ý tưởng đề tài dự án cuối kỳ.

## 2. Công việc triển khai

| Thứ | Công việc triển khai | Ngày bắt đầu (DD/MM/YYYY) | Ngày hoàn thành (DD/MM/YYYY) | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Thứ 2 | - Xem video bài giảng Module 2 về kiến thức mạng cơ bản và CIDR<br>- Tìm hiểu kiến trúc Amazon VPC, phân biệt Public/Private Subnets và Route Tables | 28/09/2026 | 28/09/2026 | [AWS Study Group YouTube](https://www.youtube.com/@AWSStudyGroup) |
| Thứ 3 | - Tham dự **AWS Cloud and AI Day Hanoi - Watch Party** tại văn phòng AWS TP.HCM (Bitexco Tầng 26)<br>- Thực hành Lab khởi tạo VPC tùy chỉnh trên AWS Console, gắn Internet Gateway (IGW) và cấu hình NAT Gateway | 29/09/2026 | 29/09/2026 | [Lab 000003 - Amazon VPC](https://000003.awsstudygroup.com/) |
| Thứ 4 | - Tìm hiểu cơ chế bảo mật mạng tầng biên trên AWS<br>- So sánh và thực hành cấu hình Security Groups (stateful) với Network ACLs (stateless) | 30/09/2026 | 30/09/2026 | [VPC Security Comparison](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-comparison.html) |
| Thứ 5 | - Lên văn phòng AWS, check-in/check-out đúng giờ<br>- Thực hành Lab kết nối VPC Peering<br>- Họp nhóm thống nhất chọn đề tài dự án **AUREL · Dining & Wine** (website nhà hàng & đặt bàn Serverless trên AWS) | 01/10/2026 | 01/10/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |
| Thứ 6 | - Dọn dẹp toàn bộ tài nguyên Lab VPC (NAT Gateway, Elastic IP) để tránh phát sinh phí ngoài ý muốn<br>- Đăng ký lịch lên văn phòng vào tuần 4 | 02/10/2026 | 02/10/2026 | [CloudFormation DeletionPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html) |

## 3. Kết quả đạt được
- Hiểu rõ cách thiết kế mạng VPC chuẩn trên AWS với Public/Private Subnets, Route Tables, IGW, NAT Gateway và VPC Peering.
- Phân biệt rõ cách áp dụng Security Groups và Network ACLs khi kiểm soát lưu lượng mạng.
- Chốt được cùng nhóm mình đề tài dự án cuối kỳ **AUREL · Dining & Wine** theo kiến trúc Serverless trên AWS và đảm bảo dọn sạch tài nguyên Lab không còn sử dụng.
