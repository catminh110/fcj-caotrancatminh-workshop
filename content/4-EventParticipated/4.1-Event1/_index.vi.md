---
title: "AWS Cloud and AI Day Hanoi - Watch Party"
menuTitle: "Event 1"
date: 2026-09-29
weight: 1
chapter: false
pre: " <b> 4.1. </b> "
---

## Thông tin sự kiện

| Thông tin | Chi tiết |
| --- | --- |
| **Tên sự kiện** | AWS Cloud and AI Day Hanoi - Watch Party (TP.HCM) |
| **Thời gian** | `29/09/2026` (`08:00 - 17:00`, Thứ 3 Tuần 3 kỳ thực tập) |
| **Địa điểm** | Văn phòng AWS Việt Nam, Tầng 26 Bitexco Financial Tower, 2 Hải Triều, Q.1, TP.HCM *(kết nối trực tiếp từ hội nghị chính tại JW Marriott Hotel Hanoi)* |
| **Vai trò** | Người tham dự (Attendee) |
| **Diễn giả chính** | **Dr. Werner Vogels** (CTO Amazon.com), **Eric Yeo** (Country General Manager AWS Việt Nam, Malaysia & Indochina), **Thứ trưởng Bộ KH&CN Hoàng Minh**, **Dr. Jens Lottner** (CEO Techcombank), **Mai Lê** (Director of Product Management, Katalon) cùng các AWS Solutions Architects, VPBank và Cloud Kinetics |

## 1. Mục tiêu sự kiện

- Theo dõi thực tế triển khai Cloud và AI tại các doanh nghiệp Việt Nam năm 2026, đặc biệt là cách các đơn vị đưa Generative AI và Agentic AI từ bản thử nghiệm (PoC) sang hệ thống vận hành thật.
- Kết nối sinh viên FPTU x FCAJ và các kỹ sư tại đầu cầu TP.HCM với hội nghị thường niên lớn nhất của AWS tại Hà Nội qua buổi Watch Party ở Bitexco.
- Tham khảo cách tổ chức kiến trúc Serverless, nền tảng dữ liệu, phân quyền bảo mật và Amazon Bedrock trước khi nhóm mình chốt thiết kế dự án cuối kỳ.

## 2. Lịch trình và nội dung chính đã theo dõi

Chương trình tại Hà Nội diễn ra cả ngày gồm phiên toàn thể buổi sáng, khu vực triển lãm và hơn 30 phiên chuyên đề buổi chiều:

| Khung giờ | Hoạt động / Phiên chia sẻ | Nội dung ghi nhận chính |
| --- | --- | --- |
| `07:30 - 09:00` | Đón khách, check-in & Expo | Nhận thẻ tham dự (`Attendee`), cài ứng dụng **AWS Cloud and AI Day Event App** theo hướng dẫn trên màn hình tại hội trường |
| `09:00 - 10:15` | Opening Keynote | **Eric Yeo** công bố kết quả nghiên cứu *Unlocking Vietnam's AI Potential 2026* (Strand Partners): khoảng **26%** doanh nghiệp Việt Nam (gần `245.000` doanh nghiệp) đã ứng dụng AI, trong đó **78%** kỳ vọng tăng trưởng doanh thu nhờ AI và hướng tới mục tiêu trung tâm AI ASEAN năm 2030. **Dr. Werner Vogels** (CTO Amazon.com) chia sẻ góc nhìn kỹ thuật về độ tin cậy, khả năng quan sát (observability) và kỷ luật vận hành hệ thống cloud khi kết hợp AI |
| `11:00 - 12:05` | Enterprise Case Study & Agentic AI | **Dr. Jens Lottner** (CEO Techcombank) trình bày chiến lược xây dựng ngân hàng "AI-First" gắn với nền tảng dữ liệu chuẩn hóa trên cloud. **Mai Lê** (Katalon) & các chuyên gia AWS trao đổi phiên *From Demo to Deployment: Solving Agentic AI's Toughest Challenges* về kiểm thử, kiểm soát hành vi agent và an toàn đầu ra khi đưa vào production |
| `13:10 - 17:00` | Technical Breakout Tracks & Recap | Các phiên kỹ thuật về **Agentic AI**, **Modern Applications** (Serverless, EKS với chia sẻ từ **VPBank**, **Cloud Kinetics**), nền tảng dữ liệu phân tích, và hạ tầng AWS tại Việt Nam (như **AWS Local Zone tại Hà Nội** phục vụ bài toán độ trễ thấp và lưu trú dữ liệu) |

## 3. Ghi nhận cá nhân và áp dụng vào dự án nhóm

Tham dự buổi Watch Party đúng vào Tuần 3 của kỳ OJT, điều làm mình chú ý nhất là khoảng cách rất lớn giữa một bản demo chạy được trên máy cá nhân và một dịch vụ đủ điều kiện chạy cho khách hàng thật. Qua phần chia sẻ của Techcombank và Katalon, mình thấy điểm nghẽn khi đưa sản phẩm lên môi trường thật hiếm khi nằm ở bản thân lời gọi API, mà nằm ở khâu chuẩn hóa dữ liệu đầu vào, giới hạn quyền truy cập, kiểm thử tự động và theo dõi log sau khi triển khai.

Phần nói chuyện của Dr. Werner Vogels cũng nhắc mình một thực tế rất gần với sinh viên ngành AI: công cụ hỗ trợ sinh mã giúp làm tính năng nhanh hơn nhiều, nhưng trách nhiệm giữ quyền IAM tối thiểu, tách biệt ranh giới dịch vụ và kiểm soát hóa đơn AWS vẫn thuộc về người kỹ sư. Hai ngày sau sự kiện (`01/10/2026`), khi nhóm **FantasticFive** ngồi lại tại văn phòng để chốt đề tài **AUREL · Dining & Wine**, tụi mình quyết định không chỉ dừng ở một giao diện đặt bàn tĩnh mà triển khai luôn trên **AWS Serverless** (`ap-southeast-1`) với giao dịch có điều kiện trên DynamoDB Single-Table, kiểm tra schema bằng Zod, xác thực quản trị qua Cognito JWT và viết bộ kiểm thử Vitest kèm smoke test để kiểm chứng từng luồng.

## 4. Hình ảnh check-in tại sự kiện

![Check-in AWS Cloud and AI Day Hanoi - Watch Party tại Bitexco TP.HCM](/images/4-EventParticipated/event1-cloud-ai-day-watch-party.jpg)

*Ảnh check-in của mình với thẻ tham dự (`Cao Trần Cát Minh - FPT University - Attendee`) tại buổi Watch Party ở tầng 26, tòa nhà Bitexco Financial Tower, TP.HCM.*
