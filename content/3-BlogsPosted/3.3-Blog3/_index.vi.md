---
title: "Nghiên cứu tối ưu Athena: đổi cách lưu dữ liệu có thể hiệu quả hơn sửa câu SQL"
menuTitle: "Blog 3"
date: 2026-11-08
weight: 3
chapter: false
pre: " <b> 3.3. </b> "
---

| Thông tin | Chi tiết |
| --- | --- |
| Tiêu đề | Nghiên cứu tối ưu Athena: đổi cách lưu dữ liệu có thể hiệu quả hơn sửa câu SQL |
| Tác giả | Cao Trần Cát Minh (Nhóm FantasticFive) |
| Ngày đăng | 08/11/2026 (giờ Việt Nam) |
| Cộng đồng | [AWS Study Group VN: Bài đăng gốc](https://www.facebook.com/groups/660548818043427/posts/2327599394671686/) |
| Chủ đề / Tags | `#AWS` `#AWSStudyGroup` `#FCAJ` `#FirstCloudAIJourney` `#AmazonAthena` `#AmazonS3` `#DataEngineering` `#CostOptimization` |

> Lưu ý phạm vi nghiên cứu: Các thử nghiệm trong bài là thiết kế nhóm mình đề xuất nhằm minh họa cách tối ưu dữ liệu và chưa có số liệu benchmark đo thực tế.

Khi truy vấn dữ liệu trên Amazon S3 bằng Amazon Athena theo cơ chế tính phí dựa trên dung lượng dữ liệu được quét (bytes scanned), giảm lượng dữ liệu phải đọc thường giúp cải thiện cả thời gian chạy lẫn chi phí. Vì Athena có nhiều chế độ tính phí khác nhau, khi lập dự toán vẫn cần đối chiếu đúng chế độ đang bật.

## 1. Lưu trữ dạng cột với Apache Parquet

Apache Parquet lưu dữ liệu theo từng cột thay vì theo dòng. Khi câu SQL chỉ chọn vài trường cần thiết, Athena bỏ qua các cột còn lại thay vì đọc toàn bộ dòng văn bản như CSV. Parquet còn giữ metadata thống kê theo từng khối (min/max, row groups) để lọc bớt các khối dữ liệu không khớp điều kiện `WHERE`, dù mức cải thiện thực tế còn tùy thuộc vào từng dạng truy vấn.

## 2. Thu hẹp phạm vi đọc bằng Partitioning trên S3

Partitioning giới hạn vùng vật lý cần đọc trên S3. Nếu log chia thư mục theo ngày (chẳng hạn `year=2026/month=11/day=08/`), câu truy vấn có điều kiện lọc đúng trên partition key sẽ chỉ đọc các phân vùng ngày tương ứng. Tạo thư mục trên S3 thôi chưa đủ; cấu hình bảng và metadata partition trong Glue/Athena phải đồng bộ theo cấu trúc đó (qua `MSCK REPAIR TABLE` hoặc Partition Projection).

## 3. Đề xuất thực nghiệm so sánh 3 cách lưu trữ

Để so sánh công bằng, cần giữ nguyên nội dung và kiểu dữ liệu tương đương trên ba cách bố trí: CSV chưa chia partition (baseline), Parquet chưa chia partition và Parquet chia partition theo ngày.

Thử nghiệm nên chạy trên ba dạng câu hỏi: đọc vài cột trong một ngày (selective query), tổng hợp dữ liệu trong một tháng và quét phần lớn toàn bộ tập dữ liệu. Ở mỗi lượt chạy cần ghi lại bytes scanned, thời gian thực thi và đối chiếu kết quả trả về tương đương, đồng thời tắt hoặc kiểm soát cache kết quả và chạy lặp nhiều lần để tránh sai số.

## 4. Đánh đổi về Small Files, chi phí chuyển đổi và bảo mật

Chia partition quá nhỏ hoặc sinh hàng nghìn tệp kích thước bé (small files) sẽ làm tăng chi phí mở tệp trên S3 và xử lý metadata, có thể làm mất phần lợi ích tiết kiệm được. Partition key phải bám sát mẫu truy vấn thực tế. Ngoài tiền quét Athena, tổng chi phí còn gồm job chuyển đổi định dạng, dung lượng lưu bản sao tối ưu và công bảo trì pipeline. Khi thực hành trên tài khoản lab, bạn nên dùng dữ liệu công khai, giới hạn quyền IAM vào đúng bucket thử nghiệm và nhớ dọn sạch cả dữ liệu trung gian lẫn thư mục lưu query output sau khi xong bài nhé.

## 5. Sơ đồ tham khảo

![Ví dụ pipeline chuyển đổi và phân vùng log để truy vấn bằng Athena](/images/3-BlogsPosted/blog3-athena-parquet.jpg)

*Ảnh: AWS Big Data Blog, kiến trúc tham khảo pipeline phân tích CloudFront access logs bằng chuyển đổi định dạng và phân vùng dữ liệu (ảnh minh họa khái niệm).*

## Tài liệu tham khảo
- [Amazon Athena Pricing](https://aws.amazon.com/athena/pricing/)
- [Amazon Athena User Guide: Columnar Storage Formats](https://docs.aws.amazon.com/athena/latest/ug/columnar-storage.html)
- [Amazon Athena User Guide: Partitioning Data](https://docs.aws.amazon.com/athena/latest/ug/partitions.html)
- [AWS Big Data Blog: Top 10 Performance Tuning Tips for Amazon Athena](https://aws.amazon.com/blogs/big-data/top-10-performance-tuning-tips-for-amazon-athena/)
- [AWS Big Data Blog: Analyze Amazon CloudFront Access Logs at Scale](https://aws.amazon.com/blogs/big-data/analyze-your-amazon-cloudfront-access-logs-at-scale/)
