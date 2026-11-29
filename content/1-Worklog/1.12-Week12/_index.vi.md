---
title: "Worklog Tuần 12 (Kế hoạch tuần cuối - Dự kiến)"
menuTitle: "Worklog Tuần 12"
date: 2026-01-01
weight: 12
chapter: false
pre: " <b> 1.12. </b> "
---

> **Ghi chú:** Các mốc từ `30/11/2026` đến `04/12/2026` là kế hoạch tuần cuối của mình trước khi khép lại kỳ thực tập OJT.

## 1. Mục tiêu tuần
- Hoàn thiện quy trình dọn dẹp tài nguyên AWS (Clean Up) an toàn, tránh phát sinh chi phí sau thực tập.
- Hoàn tất toàn bộ nội dung báo cáo song ngữ Việt và Anh và chuẩn bị buổi bảo vệ / thuyết trình tổng kết OJT.

## 2. Công việc triển khai

| Thứ | Công việc triển khai | Ngày bắt đầu (DD/MM/YYYY) | Ngày hoàn thành (DD/MM/YYYY) | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Thứ 2 | Viết hướng dẫn dọn dẹp tài nguyên (Clean Up) chi tiết: xóa Amplify App, chạy `sam delete --stack-name aurel-backend` và xóa thủ công bảng DynamoDB / bucket S3 có chính sách `Retain` | 30/11/2026 | 30/11/2026 | [CloudFormation DeletionPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html) |
| Thứ 3 | - Rà soát và đồng bộ toàn bộ nội dung song ngữ (Tiếng Việt & Tiếng Anh) trên website báo cáo Hugo<br>- Kiểm tra lại toàn bộ liên kết, bảng biểu và hình ảnh hiển thị | 01/12/2026 | 01/12/2026 | [FCAJ Project Rules](https://hcm-rules.awsfcaj.com/project) |
| Thứ 4 | Hoàn thiện phần **Tự đánh giá (Self-Assessment)** và **Chia sẻ, đóng góp ý kiến (Feedback)** cho chương trình First Cloud AI Journey | 02/12/2026 | 02/12/2026 | [FCAJ Project Rules](https://hcm-rules.awsfcaj.com/project) |
| Thứ 5 | Họp nhóm tổng duyệt slide thuyết trình, kịch bản demo trực tiếp dự án **AUREL · Dining & Wine** và phân công phần trình bày | 03/12/2026 | 03/12/2026 | [AUREL Demo Video](https://youtu.be/_Dpp0RJAG_w) |
| Thứ 6 | - Kiểm tra lần cuối toàn bộ hai kho mã nguồn GitHub (`aurel-restaurant` & `fcj-caotrancatminh-workshop`)<br>- Xuất bản GitHub Pages, nộp báo cáo thực tập và hoàn thành kỳ OJT | 04/12/2026 | 04/12/2026 | [Workshop Portfolio Repo](https://github.com/catminh110/fcj-caotrancatminh-workshop) |

## 3. Kết quả đạt được
- Hoàn thiện quy trình dọn dẹp tài nguyên AWS đầy đủ, đảm bảo kiểm soát chi phí bằng không sau khi kết thúc demo.
- Đồng bộ nội dung website báo cáo thực tập song ngữ (Tiếng Việt & Tiếng Anh) và deploy thành công lên GitHub Pages.
- Sẵn sàng cùng nhóm mình báo cáo tổng kết đồ án **AUREL · Dining & Wine** và hoàn thành tốt kỳ thực tập OJT tại FPTU x FCAJ.
