---
title: "Nghiên cứu Lambda và SQS: vì sao xử lý thành công vẫn có thể bị chạy lại?"
menuTitle: "Blog 2"
date: 2026-11-05
weight: 2
chapter: false
pre: " <b> 3.2. </b> "
---

| Thông tin | Chi tiết |
| --- | --- |
| Tiêu đề | Nghiên cứu Lambda và SQS: vì sao xử lý thành công vẫn có thể bị chạy lại? |
| Tác giả | Cao Trần Cát Minh (Nhóm FantasticFive) |
| Ngày đăng | 05/11/2026 (giờ Việt Nam) |
| Cộng đồng | [AWS Study Group VN: Bài đăng gốc](https://www.facebook.com/groups/660548818043427/posts/2326372234794402/) |
| Chủ đề / Tags | `#AWS` `#AWSStudyGroup` `#FCAJ` `#FirstCloudAIJourney` `#AWSLambda` `#AmazonSQS` `#Serverless` `#DistributedSystems` |

> Lưu ý phạm vi nghiên cứu: Các thử nghiệm trong bài là thiết kế nhóm mình đề xuất nhằm phân tích hành vi retry của kiến trúc bất đồng bộ, chưa có số liệu benchmark đo thực tế và không đại diện cho một pipeline SQS đã triển khai trong AUREL.

Một hệ thống xử lý đơn hàng hoặc dữ liệu cảm biến thường tiếp nhận công việc nhanh qua API rồi đẩy sang xử lý bất đồng bộ bằng Amazon SQS và AWS Lambda. Vấn đề dễ gây lỗi nhất là lỗi một phần batch: vài message trong cùng lượt gọi xử lý thành công trong khi một message phía sau bị lỗi.

## 1. Cơ chế at-least-once khi tích hợp Lambda và SQS

Với SQS event source mapping, Lambda đọc message từ queue và gọi function theo từng batch. Khi function chạy xong không lỗi, các message tương ứng được xóa khỏi queue. Tuy nhiên, SQS chuyển phát theo mô hình at-least-once, nên cùng một message vẫn có thể xuất hiện lại để xử lý nhiều hơn một lần.

Giả sử một batch có 10 message và message thứ sáu gây lỗi. Theo hành vi mặc định, cả batch 10 message có thể quay lại queue sau khi hết visibility timeout, kể cả 5 message đầu tiên đã ghi xong tác động nghiệp vụ. Nếu hàm xử lý tăng một bộ đếm hoặc tạo bản ghi mới mà không kiểm tra trùng lặp, dữ liệu sẽ bị nhân đôi.

## 2. Xử lý lỗi một phần batch với `ReportBatchItemFailures`

Partial batch response cho phép Lambda báo chính xác những message bị lỗi để không kéo cả batch chạy lại:

- Bật `FunctionResponseTypes: ["ReportBatchItemFailures"]` trên SQS Event Source Mapping.
- Trả về cấu trúc `batchItemFailures` gồm danh sách `itemIdentifier` của các message thất bại.

Chỉ sửa code bắt lỗi trong handler mà quên bật `ReportBatchItemFailures` ở event source mapping sẽ không có tác dụng.

```json
{
  "batchItemFailures": [
    { "itemIdentifier": "message-id-06" }
  ]
}
```

## 3. Vì sao vẫn cần Idempotency?

Giảm retry thừa vẫn chưa đủ nếu thiếu idempotency, tức khả năng nhận lại cùng một yêu cầu nhiều lần mà không tạo thêm tác động ngoài dự kiến. Hệ thống cần dùng mã yêu cầu nghiệp vụ (business request ID) để nhận diện công việc, đồng thời xử lý được tình huống hai worker chạy song song hoặc một worker dừng giữa chừng sau khi đã ghi kết quả nhưng chưa đánh dấu hoàn tất. Kiểm tra rồi mới ghi (check-then-write) tách thành hai bước riêng có thể dính race condition. Tác động ra bên ngoài như gửi email không thể nằm chung transaction với cơ sở dữ liệu, nên cần kiểm thử rõ giới hạn đó thay vì cam kết mô hình exactly-once tuyệt đối.

## 4. Đề xuất thử nghiệm, chi phí và bảo mật

Kịch bản thử nghiệm đề xuất trộn lẫn message hợp lệ, message cố ý gây lỗi và message trùng mã nghiệp vụ, sau đó đối chiếu tổng số lượt Lambda nhận message với số kết quả cuối cùng và kiểm tra xem message lỗi lặp lại có đi vào Dead-Letter Queue (DLQ) đúng ngưỡng redrive hay không. Khi thiết kế cần tính đồng bộ ba thông số: visibility timeout của queue, timeout của Lambda function và chính sách redrive policy.

Về chi phí và bảo mật, các message lỗi lặp đi lặp lại ("poison message") sẽ làm tăng số lượt chạy Lambda lẫn dung lượng CloudWatch Logs. Execution role của Lambda chỉ nên cấp quyền tối thiểu vào đúng queue và bảng đích cần dùng, đồng thời tránh ghi nguyên payload nhạy cảm vào log.

## 5. Hình ảnh minh họa

![Kết nối SQS với Lambda bằng event source mapping](/images/3-BlogsPosted/blog2-lambda-sqs.png)

*Ảnh: AWS Documentation, bước cấu hình event source mapping trong hướng dẫn Lambda và SQS (tài liệu tham khảo của AWS).*

## Tài liệu tham khảo
- [AWS Lambda Developer Guide: Using Lambda with Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html)
- [AWS Lambda Developer Guide: Reporting batch item failures](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)
- [AWS Lambda Developer Guide: Configuring a queue as an event source](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html)
- [AWS Lambda Tutorial: Using Lambda with SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs-example.html)
