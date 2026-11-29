---

title: "Worklog Tuần 6"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 1.6. </b> "

---

## 1. Mục tiêu tuần
- Học các dịch vụ cơ sở dữ liệu trên AWS (RDS, Aurora, Amazon DynamoDB).
- Thiết kế kiến trúc Single-Table trên DynamoDB và lớp lưu trữ cục bộ (`FileStore`) cho dự án AUREL.

## 2. Công việc triển khai

| Thứ | Công việc triển khai | Ngày bắt đầu (DD/MM/YYYY) | Ngày hoàn thành (DD/MM/YYYY) | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Thứ 2 | Học Module 5 về cơ sở dữ liệu quan hệ (Amazon RDS, Aurora) và cơ sở dữ liệu NoSQL (**Amazon DynamoDB**) | 19/10/2026 | 19/10/2026 | [AWS Study Group YouTube](https://www.youtube.com/@AWSStudyGroup) |
| Thứ 3 | - Tìm hiểu cách thiết kế khóa chính `pk` + `sk` trên DynamoDB<br>- Nắm cơ chế truy vấn Query/Scan và tính năng TTL tự động xóa bản ghi hết hạn | 20/10/2026 | 20/10/2026 | [DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) |
| Thứ 4 | Nghiên cứu **DynamoDB Transactions** (giao dịch nguyên tử & ghi có điều kiện) để xử lý bài toán chống đặt trùng chỗ trong cùng khung giờ | 21/10/2026 | 21/10/2026 | [DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) |
| Thứ 5 | Viết lớp `FileStore` chạy dữ liệu JSON cục bộ (`.data/aurel.json`) để nhóm mình phát triển và test giao diện độc lập trên máy cá nhân | 22/10/2026 | 22/10/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |
| Thứ 6 | - Lên văn phòng AWS, check-in/check-out đúng giờ<br>- Cùng nhóm mình chốt thiết kế bảng DynamoDB Single-Table (`menu`, `reservations`, `contacts`, `slots` giới hạn 24 khách/khung giờ, `limits` chống spam có TTL)<br>- Thứ 7 (`24/10/2026`): Tham dự **First Cloud AI Journey: Weekly Meet Up 24/10** tại văn phòng AWS (tương tác Q&A và nhận nón AWS Student Builder Group) | 23/10/2026 | 24/10/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |

## 3. Kết quả đạt được
- Hiểu rõ nguyên lý thiết kế Single-Table trên DynamoDB, cách dùng Query, TTL và Transaction chống ghi đè cạnh tranh.
- Hoàn thành lớp `FileStore` cục bộ giúp cả nhóm mình chạy thử toàn bộ API và UI mà chưa phụ thuộc vào AWS live environment.
- Chốt cấu trúc bảng DynamoDB Single-Table cho cả 5 nhóm dữ liệu chính (`menu`, `reservations`, `contacts`, `slots`, `limits`) của AUREL.
