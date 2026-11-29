---
title: "AWS Student Community Day Vietnam 2026"
menuTitle: "Event 3"
date: 2026-11-21
weight: 3
chapter: false
pre: " <b> 4.3. </b> "
---

## Thông tin sự kiện

| Thông tin | Chi tiết |
| --- | --- |
| **Tên sự kiện** | AWS Student Community Day Vietnam 2026 (`#SCDVN2026`) |
| **Thời gian** | `21/11/2026` (`08:30 - 11:30`, sáng Thứ 7 cuối Tuần 10 kỳ thực tập) |
| **Địa điểm** | Văn phòng AWS Việt Nam, Tầng 26 Bitexco Financial Tower, 2 Hải Triều, Q.1, TP.HCM *(gần 200 sinh viên & builders tham dự)* |
| **Đơn vị tổ chức** | Liên minh 4 cộng đồng **AWS Student Builder Group (ASBG)** tại TP.HCM gồm **HUFLIT**, **HCMUTE**, **PTIT** và **SGU**, đồng hành cùng **AWS** & **First Cloud AI Journey (FCAJ)** |
| **Vai trò** | Người tham dự (giao lưu cộng đồng, tham gia minigame **Quiz Quest** / **Word Quest** và lên sân khấu nhận quà từ BTC) |
| **Trang đăng ký chính thức** | [AWS Student Community Day Vietnam 2026 (Meetup)](https://www.meetup.com/aws-sbg-at-hcmc-univ-of-foreign-languages-and-info-tech/events/317238332/) |

## 1. Mục tiêu sự kiện

- Kết nối cộng đồng sinh viên yêu thích Cloud Computing và Artificial Intelligence (AI) giữa các trường đại học tại TP.HCM do chính các câu lạc bộ **AWS Student Builder Group** tổ chức.
- Cập nhật kiến thức thực tiễn về **bảo mật trong môi trường điện toán đám mây doanh nghiệp (Enterprise Cloud Security)** và định hướng phát triển nghề nghiệp cho thế hệ lập trình viên trẻ.
- Lắng nghe câu chuyện vận hành câu lạc bộ, tự học và chia sẻ kiến thức từ đại diện cả 4 trường **HUFLIT**, **HCMUTE**, **PTIT** và **SGU**, đồng thời tham gia giao lưu qua các trò chơi tương tác.

## 2. Lịch trình và nội dung chính trong buổi sáng

| Khung giờ | Hoạt động / Phiên chia sẻ | Nội dung ghi nhận chính |
| --- | --- | --- |
| `08:30 - 09:00` | Check-in & Giao lưu đầu giờ | Điểm danh sinh viên OJT FCAJ, nhận tài liệu và kết nối với các bạn sinh viên từ nhiều trường đại học tại TP.HCM. |
| `09:00 - 09:40` | Khai mạc & Chuyên đề **Enterprise Cloud Security** | Giới thiệu sự phối hợp giữa 4 AWS Student Builder Groups trong mạng lưới hơn `2.300` cộng đồng sinh viên AWS toàn cầu, nối tiếp bằng phiên chia sẻ chuyên sâu về bảo mật điện toán đám mây doanh nghiệp và câu chuyện đồng hành cùng thế hệ phát triển trẻ. |
| `09:40 - 10:50` | Chuỗi chia sẻ từ đại diện **4 AWS Student Builder Groups** (`HCMUTE`, `SGU`, `HUFLIT`, `PTIT`) | Đại diện **ASBG HCMUTE** (anh **Hồ Đặng Thái Duy**, AI & ML Engineer) chia sẻ chặng đường 1 năm phát triển từ **AWS Cloud Club (Gen 0, `31` thành viên)** lên **AWS Student Builder Group (Gen 1, `55` thành viên)** qua các chương trình *Power Up With GenAI*, *Head in the Clouds*, *CloudQuest 2026* và *Next-Gen Builders*. Các đại diện **SGU**, **HUFLIT**, **PTIT** lần lượt trình bày góc nhìn công nghệ, kinh nghiệm học chứng chỉ (`CLF`, `AIF`) và tinh thần *"Learn, Build, Share"*. |
| `10:50 - 11:30` | Minigame **Quiz Quest** & **Word Quest**, Trao quà & Bế mạc | Cả hội trường tham gia hai minigame kiểm tra phản xạ kiến thức và từ vựng dịch vụ AWS; trao quà lưu niệm cho các bạn tham gia tích cực trên sân khấu và chụp ảnh kết nối cộng đồng. |

## 3. Trải nghiệm tại hội trường và bài học rút ra

Không khí của một sự kiện do chính sinh viên bốn trường phối hợp tổ chức rất gần gũi và thoải mái. Ở phần trò chơi **Quiz Quest** và **Word Quest** cuối buổi, mình tham gia trả lời câu hỏi về các dịch vụ AWS, giành được điểm cao và được mời lên sân khấu nhận quà lưu niệm cùng các bạn đạt giải (mình đứng thứ 3 từ trái sang trong tấm ảnh chụp trên sân khấu bên dưới).

Chuyên đề **Enterprise Cloud Security** mở đầu buổi sáng cũng diễn ra rất đúng thời điểm vì ngay tuần kế tiếp (Tuần 11), nhóm mình bước vào đợt kiểm thử bản chạy thật của **AUREL · Dining & Wine** trên AWS. Nhờ các lưu ý về kiểm soát truy cập trong phiên đó, tụi mình rà lại kỹ từng điểm nhạy cảm: kiểm tra các route `/admin/*` phải trả `401` hoặc `403` khi thiếu token hay không thuộc nhóm `admin`, giữ bucket S3 Media riêng tư hoàn toàn sau presigned GET URL ngắn hạn và chỉ ghi nhận thông tin định danh request trên CloudWatch Logs. Mình cũng rất thích câu chia sẻ của anh Thái Duy bên HCMUTE (*"You don't have to be an expert to get started. You just have to be willing to take the first step"*); câu nói đó tiếp thêm động lực để mình viết nốt chuỗi blog trên **AWS Study Group** và trình bày lại bộ hướng dẫn Workshop thật rõ cho các bạn khóa sau dễ làm theo.

## 4. Hình ảnh check-in và nhận quà tại sự kiện

![Chụp ảnh nhận quà trên sân khấu tại AWS Student Community Day Vietnam 2026](/images/4-EventParticipated/event3-student-community-day-2026.jpg)

*Ảnh chụp lưu niệm cùng ban tổ chức và các bạn sinh viên sau phần trao quà minigame trên sân khấu tại tầng 26, tòa nhà Bitexco Financial Tower (mình đứng ở vị trí thứ 3 từ trái sang).*

## 5. Trang sự kiện và bài viết tổng kết cộng đồng

- [Trang sự kiện chính thức trên Meetup: AWS Student Community Day Vietnam 2026](https://www.meetup.com/aws-sbg-at-hcmc-univ-of-foreign-languages-and-info-tech/events/317238332/)
- [AWS Builder Center (Hồ Đặng Thái Duy): The Journey of AWS Student Builder Group HCMUTE After 1 Year](https://builder.aws.com/content/3LMswKxgqK3EJKbuH9ztcTdmM8v/the-journey-of-aws-student-builder-group-hcmute-after-year)
- [AWS Builder Center (#SCDVN2026 Recap): Before Every Milestone, There Is a First Step](https://builder.aws.com/content/3MXchRw8iV6fZ9K1NWrYvsxhAax/before-every-milestone-there-is-a-first-step)
