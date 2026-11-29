---

title: "Dọn dẹp tài nguyên"
date: 2026-01-01
weight: 11
chapter: false
pre: " <b> 5.11. </b> "

---

## Nguyên tắc và kiểm kê tài nguyên

> Đây là quy trình dọn dẹp dành riêng cho tài khoản lab của bạn. Không chạy lệnh xóa trên bản demo dùng chung của nhóm khi hệ thống vẫn đang phục vụ chấm bài.

Chạy `cloudformation delete-stack` không xóa hết mọi tài nguyên vì bảng DynamoDB, S3 Media Bucket, S3 Artifacts Bucket và CodeCommit Repository đều đặt `DeletionPolicy: Retain`. Trước khi xóa, bạn nhớ liệt kê toàn bộ tài nguyên vật lý và sao lưu những dữ liệu cần giữ:

```bash
aws cloudformation list-stack-resources --stack-name aurel-backend
aws cloudformation list-stack-resources --stack-name aurel-frontend
aws cloudformation list-stack-resources --stack-name aurel-artifacts
aws cloudformation list-stack-resources --stack-name aurel-observability
```

## Trình tự dọn dẹp tài nguyên lab

1. Dừng các pipeline/build đang chạy và ghi lại `AppId` cùng danh sách resource IDs từ các stack.
2. Xóa stack frontend (`aurel-frontend`) và chờ trạng thái `DELETE_COMPLETE`. CodeCommit repository có `Retain` nên vẫn giữ nguyên.
3. Xóa stack backend (`aurel-backend`) và chờ hoàn tất. Cognito User Pool, SES identity, API Gateway, Lambda và Log Group của stack sẽ bị xóa; bảng DynamoDB và S3 Media Bucket vẫn còn do `Retain`.
4. Xóa stack observability (`aurel-observability`) để gỡ CloudWatch Alarms, Dashboard và API access log group khi không còn cần log điều tra.
5. Làm trống (empty) và xóa các S3 Bucket có `Retain`, kiểm tra cả object versions, delete markers và multipart uploads (`aws s3 rm --recursive` không xóa các version cũ trên bucket bật versioning).
6. Xóa thủ công bảng DynamoDB và CodeCommit repository theo danh sách kiểm kê; kiểm tra xem còn bản sao lưu thủ công hay export nào phát sinh phí không.
7. Làm trống S3 Artifacts Bucket rồi xóa stack `aurel-artifacts`.
8. Kiểm tra lại log Amplify, SNS subscription, AWS Budgets và các region ngoài `ap-southeast-1`, sau đó theo dõi AWS Billing / Cost Explorer để xác nhận không còn chi phí tồn lưu.

```bash
aws cloudformation delete-stack --stack-name aurel-frontend
aws cloudformation wait stack-delete-complete --stack-name aurel-frontend

aws cloudformation delete-stack --stack-name aurel-backend
aws cloudformation wait stack-delete-complete --stack-name aurel-backend

aws cloudformation delete-stack --stack-name aurel-observability
aws cloudformation wait stack-delete-complete --stack-name aurel-observability
```

> Lưu ý: không dùng ký tự đại diện (wildcard) tự động khi xóa tài nguyên `Retain` để tránh xóa nhầm dữ liệu ngoài phạm vi lab.

## Tài liệu tham khảo
- [AWS CloudFormation: DeletionPolicy attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html)
- [Amazon S3: Emptying a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/empty-bucket.html)
