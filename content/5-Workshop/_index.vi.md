---
title: "AWS Cloud Workshop: Xây dựng ứng dụng nhà hàng Serverless có thể tái lập"
menuTitle: "Workshop"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5. </b> "
---

| Hạng mục | Chi tiết |
| --- | --- |
| Chủ đề Workshop | AUREL: Serverless Restaurant Platform |
| Tác giả / Nhóm | Cao Trần Cát Minh, Nhóm FantasticFive |
| AWS Region | Asia Pacific (Singapore), `ap-southeast-1` |
| Dịch vụ AWS chính | AWS Amplify Hosting, Amazon API Gateway (HTTP API), AWS Lambda, Amazon DynamoDB, Amazon S3, Amazon Cognito, Amazon SES, Amazon CloudWatch, AWS CodeCommit, AWS SAM / CloudFormation |
| Live Demo | [https://main.d2rkhtb7c0k5r7.amplifyapp.com](https://main.d2rkhtb7c0k5r7.amplifyapp.com) |
| Video Demo (YouTube) | [Dự án AWS Nhóm FantasticFive (4m21s)](https://youtu.be/_Dpp0RJAG_w) |
| Mã nguồn ứng dụng | [github.com/ndthuy21/aurel-restaurant](https://github.com/ndthuy21/aurel-restaurant) |

## Tổng quan

Trong bài Workshop này, nhóm mình dùng chính sản phẩm AUREL · Dining & Wine đang chạy trên AWS để làm bài thực hành từ bước chuẩn bị đến lúc dọn tài nguyên. Bạn có thể làm theo từng bước: chuẩn bị tài khoản, xem kiến trúc và luồng dữ liệu, chạy kiểm thử local, triển khai backend bằng AWS SAM/CloudFormation, đưa frontend lên AWS Amplify, rà soát bảo mật Well-Architected, cấu hình CloudWatch Logs/Metrics/Alarms, dự toán chi phí COST trên AWS Pricing Calculator và xóa sạch các tài nguyên `Retain` sau khi chạy lab.

## Danh mục các phần trong Workshop (5.1 đến 5.14)

<div class="box-grid">
  <a class="nav-box" href="5.1-overview/">
    <div class="nav-box-header"><span class="nav-box-num">5.1</span><span class="nav-box-title">Tổng quan &amp; Tiêu chí</span></div>
    <p class="nav-box-desc">Sản phẩm, người dùng, stack công nghệ, đầu ra và các giới hạn kỹ thuật cần nắm.</p>
  </a>
  <a class="nav-box" href="5.2-prerequisites/">
    <div class="nav-box-header"><span class="nav-box-num">5.2</span><span class="nav-box-title">Điều kiện tiên quyết</span></div>
    <p class="nav-box-desc">Tài khoản AWS, quyền IAM/SSO, công cụ CLI/Node/pnpm và kiểm tra quota ban đầu.</p>
  </a>
  <a class="nav-box" href="5.3-architecture/">
    <div class="nav-box-header"><span class="nav-box-num">5.3</span><span class="nav-box-title">Kiến trúc &amp; Luồng dữ liệu</span></div>
    <p class="nav-box-desc">Sơ đồ chuẩn AWS, luồng khách/admin/S3 Presigned URL, mô hình DynamoDB Single-Table.</p>
  </a>
  <a class="nav-box" href="5.4-local/">
    <div class="nav-box-header"><span class="nav-box-num">5.4</span><span class="nav-box-title">Bước 1: Chạy &amp; Kiểm tra Local</span></div>
    <p class="nav-box-desc">Thiết lập mã nguồn, biến môi trường cục bộ, Vitest, build và HTTP smoke tests.</p>
  </a>
  <a class="nav-box" href="5.5-backend/">
    <div class="nav-box-header"><span class="nav-box-num">5.5</span><span class="nav-box-title">Bước 2: Triển khai Backend</span></div>
    <p class="nav-box-desc">Deploy CloudFormation/SAM, seed 100 món DynamoDB, tạo admin Cognito và kiểm chứng API.</p>
  </a>
  <a class="nav-box" href="5.6-frontend/">
    <div class="nav-box-header"><span class="nav-box-num">5.6</span><span class="nav-box-title">Bước 3: Frontend &amp; CI/CD</span></div>
    <p class="nav-box-desc">Triển khai Amplify Hosting, đồng bộ CORS/APP_ORIGIN và cấu hình biến môi trường SSR.</p>
  </a>
  <a class="nav-box" href="5.7-security/">
    <div class="nav-box-header"><span class="nav-box-num">5.7</span><span class="nav-box-title">Bảo mật &amp; Well-Architected</span></div>
    <p class="nav-box-desc">Cookie HttpOnly, JWT Authorizer, thu hẹp IAM runtime, S3 riêng tư và 6 trụ cột AWS.</p>
  </a>
  <a class="nav-box" href="5.8-validation/">
    <div class="nav-box-header"><span class="nav-box-num">5.8</span><span class="nav-box-title">Kiểm thử &amp; Xác thực</span></div>
    <p class="nav-box-desc">Kết quả kiểm thử tự động/AWS, request âm tính (400/401) và kịch bản thử tải/PITR.</p>
  </a>
  <a class="nav-box" href="5.9-operations/">
    <div class="nav-box-header"><span class="nav-box-num">5.9</span><span class="nav-box-title">Logs, Metrics &amp; Runbook</span></div>
    <p class="nav-box-desc">Cấu hình CloudWatch Dashboard, 4 cảnh báo (Alarms), API access logs và runbook sự cố.</p>
  </a>
  <a class="nav-box" href="5.10-cost/">
    <div class="nav-box-header"><span class="nav-box-num">5.10</span><span class="nav-box-title">COST &amp; Tối ưu chi phí</span></div>
    <p class="nav-box-desc">Dự toán chi tiết ($12.17/tháng), kết quả AWS Pricing Calculator ($6.00/tháng) và tối ưu.</p>
  </a>
  <a class="nav-box" href="5.11-cleanup/">
    <div class="nav-box-header"><span class="nav-box-num">5.11</span><span class="nav-box-title">Dọn dẹp tài nguyên</span></div>
    <p class="nav-box-desc">Trình tự xóa các stack và xử lý thủ công tài nguyên có DeletionPolicy: Retain.</p>
  </a>
  <a class="nav-box" href="5.12-demo/">
    <div class="nav-box-header"><span class="nav-box-num">5.12</span><span class="nav-box-title">Demo &amp; Minh chứng</span></div>
    <p class="nav-box-desc">Link sản phẩm chạy thật, video demo nhóm FantasticFive, kịch bản trình bày và JSON kiểm chứng.</p>
  </a>
  <a class="nav-box" href="5.13-reflection/">
    <div class="nav-box-header"><span class="nav-box-num">5.13</span><span class="nav-box-title">Xử lý sự cố &amp; Bài học</span></div>
    <p class="nav-box-desc">8 vấn đề kỹ thuật thực tế đã xử lý, bài học rút ra và lộ trình cải tiến tiếp theo.</p>
  </a>
  <a class="nav-box" href="5.14-submission/">
    <div class="nav-box-header"><span class="nav-box-num">5.14</span><span class="nav-box-title">Hồ sơ nộp Workshop</span></div>
    <p class="nav-box-desc">Tổng hợp thông tin nộp FCAJ Portal, file tóm tắt nhóm .md và kiến trúc .xml.</p>
  </a>
</div>

## Sơ đồ kiến trúc tổng thể

![Kiến trúc website AUREL trên AWS Singapore](/images/5-Workshop/aurel-architecture.jpg)

## Tài nguyên và tệp đính kèm

| Danh mục | Tệp đính kèm | Mô tả |
| --- | --- | --- |
| SAM / CloudFormation | [template.yaml](/files/5-Workshop/cloudformation/template.yaml) · [artifacts.yaml](/files/5-Workshop/cloudformation/artifacts.yaml) · [amplify.yaml](/files/5-Workshop/cloudformation/amplify.yaml) · [amplify-codecommit.yaml](/files/5-Workshop/cloudformation/amplify-codecommit.yaml) · [observability.json](/files/5-Workshop/cloudformation/observability.json) | Template IaC cho backend, artifacts, Amplify và CloudWatch |
| Kiến trúc | [AUREL-Architecture.xml](/files/5-Workshop/architecture/AUREL-Architecture.xml) · [AUREL-Architecture.drawio](/files/5-Workshop/architecture/AUREL-Architecture.drawio) · [AUREL-Monitoring.drawio](/files/5-Workshop/architecture/AUREL-Monitoring.drawio) | Sơ đồ kiến trúc XML nộp nhóm và tệp gốc draw.io |
| Scripts | [bootstrap-admin.py](/files/5-Workshop/scripts/bootstrap-admin.py) · [configure-api-logs.py](/files/5-Workshop/scripts/configure-api-logs.py) · [create-calculator-estimate.py](/files/5-Workshop/scripts/create-calculator-estimate.py) | Script tạo admin Cognito, bật API logs và tái lập AWS Calculator |
| Dự toán và hồ sơ | [aurel-cost-estimate.csv](/files/5-Workshop/cost/aurel-cost-estimate.csv) · [aws-calculator-results.csv](/files/5-Workshop/cost/aws-calculator-results.csv) · [AUREL-Project-Summary.md](/files/5-Workshop/submission/AUREL-Project-Summary.md) | Bảng dự toán chi phí, kết quả Pricing Calculator và tóm tắt nhóm `.md` |
