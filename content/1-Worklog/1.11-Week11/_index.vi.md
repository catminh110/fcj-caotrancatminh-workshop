---
title: "Worklog Tuần 11"
date: 2026-01-01
weight: 11
chapter: false
pre: " <b> 1.11. </b> "
---

# Worklog Tuần 11

## 1. Mục tiêu tuần
- Kiểm thử đầu-cuối (End-to-End) trên môi trường AWS thực tế, kiểm tra bảo mật phân quyền và giám sát log.
- Biên soạn đầy đủ nội dung Bản đề xuất (Proposal), bài AWS Workshop, bài Blog và ghi chú sự kiện lên trang báo cáo.

## 2. Công việc triển khai

| Thứ | Công việc triển khai | Ngày bắt đầu (DD/MM/YYYY) | Ngày hoàn thành (DD/MM/YYYY) | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Thứ 2 | • Kiểm thử toàn diện bản demo trên AWS Amplify: duyệt 100 món ăn, tìm kiếm không dấu, lọc món chay, gửi yêu cầu đặt bàn và liên hệ | 23/11/2026 | 23/11/2026 | [AUREL Live Demo](https://main.d2rkhtb7c0k5r7.amplifyapp.com/) |
| Thứ 3 | • Kiểm thử bảo mật trang Admin: xác minh tài khoản không thuộc nhóm `admin` hoặc token hết hạn đều bị API Gateway/Lambda từ chối (`401`/`403`)<br>• Đảm bảo trang public không truy cập được danh sách đặt bàn/lời nhắn | 24/11/2026 | 24/11/2026 | — |
| Thứ 4 | • Kiểm tra log vận hành của AWS Lambda trên **Amazon CloudWatch** và theo dõi build/SSR log trên **AWS Amplify Console** | 25/11/2026 | 25/11/2026 | — |
| Thứ 5 | • Biên soạn nội dung chi tiết Bản đề xuất (Proposal) và các phần Tổng quan, Chuẩn bị, Module 1–3 cho bài **AWS Workshop** trên trang báo cáo | 26/11/2026 | 26/11/2026 | — |
| Thứ 6 | • Tổng hợp các bài blog kỹ thuật đã viết và ghi chú các sự kiện công nghệ đã tham gia để cập nhật lên trang portfolio thực tập | 27/11/2026 | 27/11/2026 | — |

## 3. Kết quả đạt được
- Xác nhận toàn bộ tính năng trên bản production Amplify hoạt động ổn định, không phát sinh lỗi CORS và kiểm soát chặt chẽ quyền truy cập Admin/S3.
- Kiểm tra thành công log thực tế trên CloudWatch và Amplify SSR logs.
- Hoàn thiện phần lớn nội dung Bản đề xuất (Proposal) và các module hướng dẫn thực hành của bài AWS Workshop.
