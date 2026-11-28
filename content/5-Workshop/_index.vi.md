---
title: "Workshop"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5. </b> "
---

# AWS Cloud Workshop

## Thông tin chung

| Hạng mục | Chi tiết |
| --- | --- |
| **Tiêu đề Workshop** | `[TODO: Tiêu đề AWS Workshop]` |
| **Tác giả** | Cao Trần Cát Minh |
| **AWS Region sử dụng** | `[TODO: Ví dụ ap-southeast-1 / us-east-1]` |
| **Dịch vụ AWS chính** | `[TODO: Liệt kê các dịch vụ AWS cốt lõi]` |
| **Thư mục file đính kèm** | `static/files/5-Workshop/` |

## Các phần trong Workshop

<div class="box-grid">
  <a class="nav-box" href="5.1-workshop-overview/">
    <div class="nav-box-header"><span class="nav-box-num">5.1</span><span class="nav-box-title">Tổng quan &amp; Kiến trúc</span></div>
    <p class="nav-box-desc">Bối cảnh bài toán, sơ đồ kiến trúc AWS tổng thể và phân tích các thành phần chính.</p>
  </a>
  <a class="nav-box" href="5.2-prerequiste/">
    <div class="nav-box-header"><span class="nav-box-num">5.2</span><span class="nav-box-title">Các bước chuẩn bị</span></div>
    <p class="nav-box-desc">Tài khoản AWS, quyền IAM, cài đặt CLI/IaC và khởi tạo môi trường ban đầu.</p>
  </a>
  <a class="nav-box" href="5.3-module-1/">
    <div class="nav-box-header"><span class="nav-box-num">5.3</span><span class="nav-box-title">Module 1: Hạ tầng cốt lõi</span></div>
    <p class="nav-box-desc">Thiết lập VPC, subnets, security groups, IAM roles và tài nguyên lưu trữ nền tảng.</p>
  </a>
  <a class="nav-box" href="5.4-module-2/">
    <div class="nav-box-header"><span class="nav-box-num">5.4</span><span class="nav-box-title">Module 2: Triển khai dịch vụ</span></div>
    <p class="nav-box-desc">Triển khai compute, container/serverless, cơ sở dữ liệu và ứng dụng.</p>
  </a>
  <a class="nav-box" href="5.5-module-3/">
    <div class="nav-box-header"><span class="nav-box-num">5.5</span><span class="nav-box-title">Module 3: Kiểm thử &amp; Bảo mật</span></div>
    <p class="nav-box-desc">Kiểm thử đầu-cuối, giám sát CloudWatch, logs, cảnh báo và siết chặt bảo mật.</p>
  </a>
  <a class="nav-box" href="5.6-cleanup/">
    <div class="nav-box-header"><span class="nav-box-num">5.6</span><span class="nav-box-title">Dọn dẹp tài nguyên</span></div>
    <p class="nav-box-desc">Thứ tự xóa tài nguyên và script dọn dẹp để tránh phát sinh chi phí ngoài ý muốn.</p>
  </a>
</div>

## Mục tiêu & Kiến trúc tổng thể

### Mục tiêu bài học
- `[TODO: Mục tiêu 1]`
- `[TODO: Mục tiêu 2]`
- `[TODO: Mục tiêu 3]`

### Sơ đồ kiến trúc tổng thể
- **Đường dẫn sơ đồ dự kiến:** `/images/5-Workshop/5.1-Workshop-overview/overall-architecture.png`

<!-- Bỏ comment và cập nhật tên file khi có sơ đồ kiến trúc:
![Sơ đồ kiến trúc AWS tổng thể](/images/5-Workshop/5.1-Workshop-overview/overall-architecture.png)
-->

## Tài nguyên & File đính kèm

| Danh mục | Đường dẫn thư mục | Mô tả |
| --- | --- | --- |
| **CloudFormation** | `static/files/5-Workshop/cloudformation/` | Template hạ tầng (`.yaml`, `.yml`, `.json`) |
| **Terraform** | `static/files/5-Workshop/terraform/` | Mã nguồn Terraform và file biến `.tfvars` |
| **Docker** | `static/files/5-Workshop/docker/` | `Dockerfile` và cấu hình `docker-compose.yml` |
| **Scripts** | `static/files/5-Workshop/scripts/` | Script triển khai, kiểm thử và dọn dẹp tài nguyên |
