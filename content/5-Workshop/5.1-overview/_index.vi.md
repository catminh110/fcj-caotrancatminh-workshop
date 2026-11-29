---

title: "Tổng quan và tiêu chí hoàn thành"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.1. </b> "

---

## Sản phẩm và người sử dụng

AUREL là thương hiệu nhà hàng minh họa theo giao diện dark/gold. Khách truy cập xem được 100 món ăn Việt Nam, ảnh không gian có ghi nguồn đầy đủ, gửi yêu cầu đặt bàn và gửi lời nhắn liên hệ. Nhân viên có tài khoản Amazon Cognito thuộc nhóm `admin` đăng nhập vào cổng quản trị để quản lý dữ liệu.

Yêu cầu đặt bàn luôn bắt đầu ở trạng thái `pending` để nhân viên xác nhận hoặc hủy thủ công. Gửi biểu mẫu thành công nghĩa là hệ thống đã ghi nhận yêu cầu vào cơ sở dữ liệu, chưa phải xác nhận bàn tự động.

## Công nghệ sử dụng

Frontend và lớp BFF chạy Next.js `15.5.28`, React `19`, TypeScript, Tailwind CSS, Zod, AWS SDK v3 trên Node.js `22` và `pnpm 11.25.0`, host tại AWS Amplify Hosting (`WEB_COMPUTE`). Phần compute và API dùng AWS Lambda (`arm64`, `256 MB`, timeout `20 giây`) kết hợp Amazon API Gateway HTTP API tại `ap-southeast-1` (Singapore). Dữ liệu và vận hành sử dụng Amazon DynamoDB (`PAY_PER_REQUEST`, SSE, PITR, TTL), Amazon S3 riêng tư, Amazon Cognito User Pool, Amazon SES, Amazon CloudWatch và AWS CodeCommit.

## Đầu ra của Workshop

- Website gồm 7 trang kết nối trực tiếp với backend AWS qua HTTPS.
- Thực đơn 100 món kèm ảnh WebP tự lưu trữ và bảng ghi nhận nguồn, giấy phép ảnh.
- Tách biệt API công khai và API quản trị bằng Cognito JWT Authorizer.
- Giao dịch DynamoDB giới hạn sức chứa mỗi khung giờ (tối đa 24 khách/slot) kèm UUID chống ghi trùng yêu cầu.
- Đầy đủ template hạ tầng (SAM/CloudFormation), hướng dẫn build/deploy, kiểm thử, quan sát vận hành, dự toán chi phí và quy trình dọn tài nguyên.

## Các giới hạn bạn cần nắm trước khi làm

Mình điểm qua trước một vài giới hạn thực tế của phiên bản hiện tại để bạn dễ đối chiếu khi thực hành: Amazon SES hiện ở chế độ sandbox, admin MFA chưa có giao diện xử lý challenge và hệ thống chưa triển khai Outbox/SQS queue. Mô hình sức chứa chỉ tính theo từng giờ đến, chưa tính khoảng thời gian dùng bữa chồng lấn hay gán bàn vật lý.

Ảnh không gian là tư liệu tham khảo từ nhiều địa điểm có ghi nguồn, không phải ảnh của một nhà hàng AUREL có thật. Tính năng upload ảnh món ăn tải trực tiếp lên S3 riêng tư và hiển thị qua URL GET ký sẵn, chưa thay thế toàn bộ ảnh catalog gốc. Mọi chỉ tiêu hiệu năng hay sơ đồ mở rộng về sau đều là phương án đề xuất, không phải tính năng đã chạy trên production.
