---
title: "Amazon EC2: Loại bỏ Hardcode Access Key và Bảo mật Workload với IAM Instance Profile"
menuTitle: "Blog 1"
date: 2026-11-10
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
---

| Thông tin | Chi tiết |
| --- | --- |
| Tiêu đề | Amazon EC2: Loại bỏ Hardcode Access Key và Bảo mật Workload với IAM Instance Profile |
| Tác giả | Cao Trần Cát Minh |
| Ngày đăng | 10/11/2026 |
| Cộng đồng | [AWS Study Group VN: Bài đăng gốc](https://www.facebook.com/groups/awsstudygroupfcj/posts/2332479147517044) |
| Chủ đề / Tags | `#AWS` `#AWSStudyGroup` `#FCAJ` `#CloudSecurity` `#IAM` `#EC2` `#InstanceProfile` `#IMDSv2` |

Khi mới triển khai ứng dụng trên Amazon EC2, mình thấy nhiều bạn thường tạo IAM User, sinh một cặp Access Key tĩnh rồi lưu thẳng trong biến môi trường hoặc file cấu hình trên máy chủ. Cách làm này vô tình để lại khóa xác thực dài hạn trên ổ cứng và mình hoàn toàn có thể thay thế gọn gàng hơn bằng IAM Instance Profile.

## 1. Rủi ro khi dùng Static Access Key trên EC2

Khi ứng dụng trên EC2 gọi Amazon S3 hoặc CloudWatch bằng `aws configure` hay bộ khóa Access Key ID và Secret Access Key lưu sẵn trong file, máy chủ đang giữ các thông tin xác thực dài hạn (long-term credentials).

Các khóa tĩnh này không tự hết hạn. Nếu máy chủ bị xâm nhập hoặc mã nguồn bị đẩy nhầm lên GitHub, GitLab ở chế độ công khai, người ngoài có thể dùng cặp khóa đó truy cập tài nguyên AWS của tài khoản. Khi hệ thống tăng lên nhiều máy chủ, việc thu hồi, cập nhật và xoay vòng (rotate) khóa thủ công mỗi lần đổi nhân sự hoặc theo định kỳ cũng tốn công và dễ bỏ sót.

## 2. Cơ chế hoạt động của IAM Role và Instance Profile

IAM Instance Profile là đối tượng trung gian gắn một IAM Role trực tiếp vào máy chủ EC2 lúc khởi tạo hoặc khi máy chủ đang chạy.

Cơ chế này dựa trên AWS Security Token Service (AWS STS) và Instance Metadata Service (IMDSv2). Khi ứng dụng hoặc AWS CLI/SDK trên EC2 thực hiện lời gọi API, SDK tự động hỏi địa chỉ nội bộ `169.254.169.254` qua IMDSv2 để lấy bộ chứng thực tạm thời gồm Access Key ID, Secret Access Key và một Session Token có thời hạn ngắn. Trước khi token hết hạn, hệ thống tự yêu cầu AWS STS cấp cặp mới mà không cần khởi động lại ứng dụng hay sửa mã nguồn.

## 3. Thực thi nguyên tắc quyền tối thiểu (Least Privilege)

Ngoài việc tự xoay vòng token, IAM Role cho phép giới hạn phạm vi quyền của từng máy chủ bằng IAM Policy đi kèm. Với cách này, mình chỉ cần cấp đúng quyền mà ứng dụng trên EC2 cần, ví dụ chỉ được ghi object vào một S3 Bucket cụ thể hoặc đẩy log vào một CloudWatch Log Group nhất định. Mỗi khi cần cập nhật quyền, mình chỉ sửa Policy của IAM Role một lần và thay đổi áp dụng ngay cho mọi EC2 đang gắn Role đó, không phải đăng nhập vào từng máy để chỉnh thủ công.

## 4. Các bước triển khai và kiểm chứng

Bạn có thể cấu hình nhanh trên AWS Management Console qua 3 bước sau:

1. Truy cập IAM Console, chọn Create role với Trusted entity là AWS service và Use case là EC2. Gắn policy ứng dụng cần (như quyền S3 giới hạn theo bucket), kèm `AmazonSSMManagedInstanceCore` nếu muốn quản trị máy chủ qua AWS Systems Manager Session Manager mà không cần mở port 22 (SSH).
2. Trong EC2 Console, chọn máy chủ cần cấp quyền, mở `Actions > Security > Modify IAM role`, chọn Role vừa tạo và lưu lại.
3. Kết nối vào EC2 và chạy `aws sts get-caller-identity`. Nếu kết quả trả về ARN của IAM Role vừa gắn mà không cần chạy `aws configure`, cấu hình đã hoạt động.

```bash
# Kiểm chứng định danh IAM Role đang gắn trên EC2 (không cần aws configure)
aws sts get-caller-identity

# Kiểm tra lấy token phiên IMDSv2 và truy vấn tên IAM Role gắn với EC2
TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")
curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/iam/security-credentials/
```

## 5. Hình ảnh bài viết và sơ đồ luồng hoạt động

![Blog 1 - AWS EC2 Instance Profile](/images/3-BlogsPosted/blog1-ec2-instance-profile.jpg)

## Tài liệu tham khảo và thực hành
- [AWS IAM User Guide: Using an IAM role to grant permissions to applications running on Amazon EC2 instances](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html)
- [Amazon EC2 User Guide: Configure the Instance Metadata Service (IMDSv2)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html)
- [FCAJ Lab 000048: IAM Instance Profile & EC2 Security](https://000048.awsfcaj.com/)
