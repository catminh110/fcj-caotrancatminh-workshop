---
title: "First Cloud AI Journey: Weekly Meet Up 24/10"
menuTitle: "Event 2"
date: 2026-10-24
weight: 2
chapter: false
pre: " <b> 4.2. </b> "
---

## Thông tin sự kiện

| Thông tin | Chi tiết |
| --- | --- |
| **Tên sự kiện** | First Cloud AI Journey: Weekly Meet Up 24/10 |
| **Thời gian** | `24/10/2026` (`09:00 - 12:05`, Thứ 7 Tuần 6 kỳ thực tập) |
| **Địa điểm** | Văn phòng AWS Việt Nam, Tầng 26 Bitexco Financial Tower, 2 Hải Triều, Q.1, TP.HCM |
| **Vai trò** | Người tham dự (tương tác hỏi đáp Q&A trực tiếp và nhận nón quà tặng từ BTC) |
| **Diễn giả** | **Anh Kiệt Trần** (AI Engineer, Re AI), **Anh Long** (Cloud Engineer, Steam Solutions), **Anh Thịnh** (Cloud & Security Engineer, Steam Solutions), **Anh Nguyễn Xuân An / Sona** (FPT Software & Leader AWS Student Builder Group HCMUTE), **Bạn Hiếu Nghĩa** (Leader AWS Student Builder Group HCMUT) & **Anh Khoa** (Technical Lead, ACB) |
| **Video ghi hình** | [AWS Study Group Livestream (24/10/2026)](https://www.youtube.com/watch?v=dJiP5890kTg) |

## 1. Mục tiêu sự kiện

- Tìm hiểu các kiến trúc triển khai **AI Agent** thực tế trong doanh nghiệp trên nền tảng AWS: từ Voice AI trong Contact Center, quản trị đa tài khoản, rà soát bảo mật tự động cho tới **Amazon Bedrock AgentCore** và quy trình lập trình cùng **AWS Kiro**.
- Học hỏi kinh nghiệm xử lý sự cố thực tế từ các kỹ sư đang làm việc trực tiếp với khách hàng và hệ thống production tại Việt Nam.
- Giao lưu, trao đổi Q&A với các anh chị kỹ sư, mentor FCAJ và cộng đồng AWS Student Builder Group giữa các trường đại học tại TP.HCM.

## 2. Nội dung các phiên chia sẻ trong chương trình

| Thời lượng (Video) | Diễn giả & Chủ đề | Nội dung trọng tâm |
| --- | --- | --- |
| `00:00:16 - 00:40:51` | **Anh Kiệt Trần (Re AI)**<br>*Voice AI / Voice Agent cho Contact Center & phỏng vấn tự động* | So sánh 3 kiến trúc **Cascade** (`ASR/STT -> NLU/LLM -> TTS`, dễ tinh chỉnh tiếng Việt, độ trễ đo thực tế khoảng `1.8s`), **Speech-to-Speech** và **Full Duplex**. Trình bày luồng cuộc gọi (`SIP Server -> WebRTC/UDP -> Noise Cancel -> VAD -> STT -> LLM -> Guardrails -> TTS`), triển khai Multi-AZ kèm GPU qua AWS PrivateLink và live demo trợ lý AI "Mai" gọi phỏng vấn trực tiếp trên sân khấu (chi phí vận hành tham khảo khoảng `3.000 VNĐ/cuộc gọi`). |
| `00:40:53 - 01:00:52` | **Anh Long (Steam Solutions)**<br>*Chia sẻ tài nguyên đa tài khoản với AWS RAM trong AWS Organizations* | Cách dùng **AWS Resource Access Manager (RAM)** chia sẻ hơn 40 loại tài nguyên (VPC Subnets, Reserved EC2 Instances, dữ liệu/AI) mà không tốn phí dịch vụ RAM. Kết hợp **IAM Policy** với trần quyền (**SCPs / Guardrails**) theo mô hình **Landing Zone** (`Infrastructure`, `Security`, `Workload OU`), đồng bộ `AZ ID` bằng Terraform/CloudFormation để tránh phí cross-AZ và kiểm toán toàn bộ qua **AWS CloudTrail**. |
| `01:00:59 - 01:41:16` | **Anh Thịnh (Steam Solutions)**<br>*Tự động hóa bảo mật ứng dụng với AWS Security Agent* | Trình diễn 3 lớp kiểm tra: **Design Security Review** (rà soát kiến trúc/Terraform), **Code Security Review** (quét toàn bộ repository & comment ngay trên PR GitHub/GitLab), và **On-Demand Penetration Testing** (giả lập user đăng nhập, vẽ attack graph, trả findings kèm reproduce steps; lưu ý chỉ chạy trên `SIT/UAT`, không chạy trên `production`). Phần Q&A nhấn mạnh **Shared Responsibility Model** và cảnh báo lỗi lộ API key / mở public S3 bucket. |
| `01:41:17 - 02:11:44` | **Anh Nguyễn Xuân An / Sona (FPT Software & HCMUTE)**<br>*Amazon Bedrock AgentCore (Runtime & Memory)* | Giải pháp đưa AI Agent lên production gồm **AgentCore Runtime** (môi trường serverless chạy container/ZIP qua CodeBuild & ECR trên microVM dùng EC2 Spot cô lập theo `Session ID`) và **AgentCore Memory** kết hợp **Short-term Memory** (đồng bộ theo từng phiên/nhánh) với **Long-term Memory** (trích xuất bất đồng bộ *Summary*, *User Preference*, *Semantic*, *Episodic*). Chia sẻ tinh thần cộng đồng *"Learn, Build, Share"*. |
| `02:11:54 - 02:58:15` | **Bạn Hiếu Nghĩa (HCMUT) & Anh Khoa (Tech Lead, ACB)**<br>*Spec-Driven Development & vận hành AI Agent 24/7 với AWS Kiro* | Giới thiệu hệ sinh thái **AWS Kiro** (5 client: IDE, CLI, Kiro Autonomous Web, Mobile beta), quy trình **Spec-Driven Development** (`plan -> design -> tasks`), file quy tắc **Steering**, auto-compact ngữ cảnh, chặn lệnh xóa hạ tầng và che (`mask`) secret. Anh Khoa demo thực tế Kiro chạy trên EC2 kết nối **Telegram Bot**: kiểm tra sức khỏe AWS mỗi 5 phút, tổng hợp tin AI lúc 6h sáng, tạo dashboard artifact việc làm IT và tự động review Pull Request phát hiện rò rỉ `PII` trên GitHub. |

## 3. Tương tác hỏi đáp và áp dụng thực tế

Cuối buổi sáng (`02:54:46 - 02:58:00` trong video livestream), ban tổ chức dành phần quà cuối cùng là chiếc nón **AWS Student Builder Group** cho câu hỏi về **AWS Kiro**: kể tên 3 dòng mô hình AI thuộc các nhà cung cấp (provider) khác nhau đang được hỗ trợ trong Kiro, không tính các biến thể cùng một họ như Opus, Sonnet hay Haiku. Mình giơ tay nhận micro ở dưới hội trường, trả lời cùng phần gợi mở của diễn giả về 3 nhánh mô hình khác nhà cung cấp (Claude của Anthropic, nhóm mô hình OpenAI và các mô hình đa nhà cung cấp như Kimi 2.5 / DeepSeek) và nhận được chiếc nón kỷ niệm ngay tại buổi gặp mặt.

Về mặt kỹ thuật, hai phần mình ghi chép kỹ nhất hôm đó là **AWS Security Agent** của anh Thịnh và demo review Pull Request tự động bắt lỗi lộ `PII` bằng Kiro của anh Khoa. Khi dùng công cụ AI để đẩy nhanh tốc độ viết code, rủi ro để lọt thông tin nhạy cảm, đặt nhầm biến môi trường phía client hoặc mở nhầm quyền bucket S3 rất dễ xảy ra nếu không kiểm tra trước lúc gộp nhánh. Bước sang Tuần 7 và Tuần 8 để viết code cho **AUREL · Dining & Wine**, nhóm mình áp dụng luôn nguyên tắc này: giữ biến bí mật ngoài gói bundle trình duyệt, bật cả 4 cờ Block Public Access trên S3 Media Bucket, cấu hình log API chỉ lưu metadata (bỏ qua email, số điện thoại khách đặt bàn và header `Authorization`), đồng thời kiểm tra dữ liệu đầu vào bằng Zod ở cả hai đầu frontend và Lambda.

## 4. Hình ảnh check-in và phần quà tại sự kiện

![Check-in cùng phần quà nón AWS Student Builder Group tại Weekly Meet Up 24/10](/images/4-EventParticipated/event2-weekly-meetup-24-10.jpg)

*Ảnh check-in của mình tại văn phòng AWS (tầng 26 Bitexco) cùng chiếc nón **AWS Student Builder Group** nhận được khi tham gia trả lời câu hỏi tương tác ở cuối buổi.*

## 5. Video ghi hình buổi Meet Up

<div style="margin: 1rem 0 1.5rem 0">
  <iframe src="https://www.youtube.com/embed/dJiP5890kTg" title="First Cloud AI Journey: Weekly Meet Up 24/10" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen style="display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:4px"></iframe>
</div>

Liên kết gốc trên YouTube: [First Cloud AI Journey: Weekly Meet Up 24/10 (AWS Study Group)](https://www.youtube.com/watch?v=dJiP5890kTg)
