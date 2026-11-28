---
title: "Nhật ký công việc"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 1. </b> "
---

# Báo Cáo Worklog Thực Tập Tại AWS (12 Tuần)

- **Tác giả:** Cao Trần Cát Minh
- **File mẫu (CSV):** [Tải xuống Template Worklog Thực tập AWS 12 tuần (CSV)](/files/1-Worklog/worklog-12-tuan-template.csv)

## Chọn nhanh theo tuần

<div class="box-grid-4">
  <a class="nav-box" href="1.1-week1/"><div class="nav-box-header"><span class="nav-box-num">W01</span><span class="nav-box-title">Tuần 1</span></div></a>
  <a class="nav-box" href="1.2-week2/"><div class="nav-box-header"><span class="nav-box-num">W02</span><span class="nav-box-title">Tuần 2</span></div></a>
  <a class="nav-box" href="1.3-week3/"><div class="nav-box-header"><span class="nav-box-num">W03</span><span class="nav-box-title">Tuần 3</span></div></a>
  <a class="nav-box" href="1.4-week4/"><div class="nav-box-header"><span class="nav-box-num">W04</span><span class="nav-box-title">Tuần 4</span></div></a>
  <a class="nav-box" href="1.5-week5/"><div class="nav-box-header"><span class="nav-box-num">W05</span><span class="nav-box-title">Tuần 5</span></div></a>
  <a class="nav-box" href="1.6-week6/"><div class="nav-box-header"><span class="nav-box-num">W06</span><span class="nav-box-title">Tuần 6</span></div></a>
  <a class="nav-box" href="1.7-week7/"><div class="nav-box-header"><span class="nav-box-num">W07</span><span class="nav-box-title">Tuần 7</span></div></a>
  <a class="nav-box" href="1.8-week8/"><div class="nav-box-header"><span class="nav-box-num">W08</span><span class="nav-box-title">Tuần 8</span></div></a>
  <a class="nav-box" href="1.9-week9/"><div class="nav-box-header"><span class="nav-box-num">W09</span><span class="nav-box-title">Tuần 9</span></div></a>
  <a class="nav-box" href="1.10-week10/"><div class="nav-box-header"><span class="nav-box-num">W10</span><span class="nav-box-title">Tuần 10</span></div></a>
  <a class="nav-box" href="1.11-week11/"><div class="nav-box-header"><span class="nav-box-num">W11</span><span class="nav-box-title">Tuần 11</span></div></a>
  <a class="nav-box" href="1.12-week12/"><div class="nav-box-header"><span class="nav-box-num">W12</span><span class="nav-box-title">Tuần 12</span></div></a>
</div>

## Bảng tổng hợp 12 tuần

| Tuần | Mục tiêu tuần | Kết quả đạt được | Chi tiết |
| --- | --- | --- | --- |
| Tuần 1 | Nắm quy định AWS HCM, lập nhóm và tạo tài khoản AWS & FCAJ | Kích hoạt thành công tài khoản AWS/FCAJ, lập nhóm 4 bạn và thiết lập môi trường làm việc | [Tuần 1](1.1-week1/) |
| Tuần 2 | Onboarding văn phòng AWS (`21/09`), nhận $200 credit, cấu hình IAM/Budgets/CLI & học Module 1 | Hoàn thành 5 tasks nhận $200 credit, thiết lập IAM User/MFA, Budgets, AWS CLI & nắm hạ tầng AWS | [Tuần 2](1.2-week2/) |
| Tuần 3 | Học mạng AWS (VPC, IGW/NAT, SG/NACL), check-in văn phòng (`01/10`) & chốt đề tài dự án | Hoàn thành Lab VPC/Peering, dọn tài nguyên sạch sẽ & chốt dự án Serverless **AUREL · Dining & Wine** | [Tuần 3](1.3-week3/) |
| Tuần 4 | Học dịch vụ Compute (EC2, ALB, Auto Scaling, Lambda/API Gateway) & check-in (`05/10`) | Thành thạo EC2/User Data, xác định kiến trúc Serverless cho AUREL & liệt kê đủ luồng nghiệp vụ | [Tuần 4](1.4-week4/) |
| Tuần 5 | Học Storage (EBS/EFS/S3), S3 Presigned URL, check-in (`14/10`) & khởi tạo mã nguồn AUREL | Nắm vững S3/Presigned URLs, dựng khung Next.js 15 dark/gold, nạp 100 món mẫu & nháp Proposal | [Tuần 5](1.5-week5/) |
| Tuần 6 | Học Database (RDS, DynamoDB), thiết kế Single-Table & check-in văn phòng (`23/10`) | Xây dựng `FileStore` local (`.data/aurel.json`) và chốt thiết kế Single-Table DynamoDB (`pk` + `sk`, TTL) | [Tuần 6](1.6-week6/) |
| Tuần 7 | Xây dựng UI khách hàng AUREL & nghiên cứu Cognito User Pool, JWT Authorizer, AWS SAM | Hoàn thành `/`, `/about`, `/gallery`, `/menu`, `/reservation`, `/contact` kèm Zod & khung `infra/template.yaml` | [Tuần 7](1.7-week7/) |
| Tuần 8 | Phát triển backend Lambda, `DynamoStore`, tích hợp Cognito, SES, CloudWatch & check-in (`04/11`) | Hoàn tất API/Lambda, Cognito cookie `HttpOnly` nhóm `admin`, gửi thư SES & rate limiting | [Tuần 8](1.8-week8/) |
| Tuần 9 | Đóng gói production, deploy SAM (`10/11`), kết nối Amplify Hosting & review (`14/11`) | Deploy stack `aurel-backend` (`ap-southeast-1`), chạy demo Amplify & hoàn thành review tiến độ | [Tuần 9](1.9-week9/) |
| Tuần 10 | Upload ảnh S3 Presigned URL, hoàn thiện tài liệu kỹ thuật, kiểm thử & check-in (`17/11`) | Hoàn thành upload ảnh S3, `docs/guide.md`, phương án CodeCommit, pass `pnpm check` & `pnpm test:smoke` | [Tuần 10](1.10-week10/) |
| Tuần 11 | Kiểm thử E2E trên AWS live, kiểm tra bảo mật/CloudWatch & viết Proposal/Workshop | Xác nhận demo Amplify ổn định, log CloudWatch sạch & hoàn thiện nội dung Proposal, Workshop, Blog | [Tuần 11](1.11-week11/) |
| Tuần 12 | Hoàn thiện quy trình Clean Up AWS, đồng bộ báo cáo song ngữ & tổng duyệt OJT | Đảm bảo quy trình xóa tài nguyên `Retain`, xuất bản GitHub Pages & sẵn sàng báo cáo tổng kết | [Tuần 12](1.12-week12/) |
