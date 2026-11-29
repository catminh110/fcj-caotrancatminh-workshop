---
title: "Báo Cáo Worklog Thực Tập Tại AWS (12 Tuần)"
menuTitle: "Nhật ký công việc"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 1. </b> "
---

Nhật ký công việc của mình từ `14/09/2026` đến `04/12/2026` tại chương trình FPTU x FCAJ, ghi lại từng buổi lên văn phòng AWS, các bài lab tự học trong tuần và quá trình nhóm **FantasticFive** phát triển dự án **AUREL · Dining & Wine**. Bạn có thể tải bản tổng hợp dạng bảng tính tại đây: [worklog-12-tuan-template.csv](/files/1-Worklog/worklog-12-tuan-template.csv).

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

## Tóm tắt 12 tuần thực tập

| Tuần | Mục tiêu tuần | Kết quả đạt được | Chi tiết |
| --- | --- | --- | --- |
| Tuần 1 | Đọc quy định văn phòng AWS HCM, lập nhóm và tạo tài khoản AWS & FCAJ | Kích hoạt xong tài khoản AWS/FCAJ, lập nhóm 4 bạn và chuẩn bị môi trường học tập | [Tuần 1](1.1-week1/) |
| Tuần 2 | Onboarding văn phòng AWS (`21/09`), nhận $200 credit, cấu hình IAM/Budgets/CLI & học Module 1 | Xong 5 tasks nhận $200 credit, cài IAM User/MFA, Budgets, AWS CLI & học hạ tầng AWS | [Tuần 2](1.2-week2/) |
| Tuần 3 | Học mạng AWS (VPC, IGW/NAT, SG/NACL), dự Watch Party (`29/09`) & chốt đề tài (`01/10`) | Làm xong Lab VPC/Peering, xóa tài nguyên sau lab & chốt đề tài **AUREL · Dining & Wine** | [Tuần 3](1.3-week3/) |
| Tuần 4 | Học dịch vụ Compute (EC2, ALB, Auto Scaling, Lambda/API Gateway) & check-in (`05/10`) | Thực hành EC2/User Data, chọn hướng Serverless cho AUREL & liệt kê các luồng chức năng | [Tuần 4](1.4-week4/) |
| Tuần 5 | Học Storage (EBS/EFS/S3), S3 Presigned URL, check-in (`14/10`) & khởi tạo mã nguồn AUREL | Thực hành S3/Presigned URLs, dựng khung Next.js 15 dark/gold, tạo 100 món mẫu & nháp Proposal | [Tuần 5](1.5-week5/) |
| Tuần 6 | Học Database (RDS, DynamoDB), thiết kế Single-Table, check-in (`23/10`) & dự Meet Up (`24/10`) | Viết `FileStore` local (`.data/aurel.json`) và chốt bảng DynamoDB Single-Table (`pk` + `sk`, TTL) | [Tuần 6](1.6-week6/) |
| Tuần 7 | Dựng giao diện khách hàng AUREL & tìm hiểu Cognito User Pool, JWT Authorizer, AWS SAM | Xong các trang `/`, `/about`, `/gallery`, `/menu`, `/reservation`, `/contact` kèm Zod & khung `infra/template.yaml` | [Tuần 7](1.7-week7/) |
| Tuần 8 | Viết backend Lambda, `DynamoStore`, tích hợp Cognito, SES, CloudWatch & check-in (`04/11`) | Chạy xong API/Lambda, Cognito cookie `HttpOnly` nhóm `admin`, gửi email SES & giới hạn tần suất | [Tuần 8](1.8-week8/) |
| Tuần 9 | Đóng gói bản phát hành, deploy SAM (`10/11`), kết nối Amplify Hosting, dự Cloud Mastery #1 & review (`14/11`) | Deploy stack `aurel-backend` (`ap-southeast-1`), đưa web lên Amplify, dự AI From Scratch & báo cáo tiến độ | [Tuần 9](1.9-week9/) |
| Tuần 10 | Upload ảnh S3 Presigned URL, viết tài liệu, chạy Vitest/smoke, check-in (`17/11`) & dự `#SCDVN2026` | Xong upload ảnh S3, `docs/guide.md`, nhánh CodeCommit, pass `pnpm check` & `pnpm test:smoke` | [Tuần 10](1.10-week10/) |
| Tuần 11 | Kiểm thử bản chạy thật trên AWS, rà phân quyền/CloudWatch & viết Proposal, Workshop, Blog | Xác minh bản Amplify chạy ổn định, log CloudWatch không lộ thông tin khách & viết xong bài báo cáo | [Tuần 11](1.11-week11/) |
| Tuần 12 | Viết quy trình dọn tài nguyên AWS, rà soát bản song ngữ Việt và Anh & tổng duyệt báo cáo OJT | Kiểm tra bước xóa tài nguyên `Retain`, xuất bản GitHub Pages & tổng duyệt demo cùng nhóm | [Tuần 12](1.12-week12/) |
