---
title: "Blog 1"
date: 2026-11-10
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
---

# Amazon EC2: Loại bỏ Hardcode Access Key và Bảo mật Workload với IAM Instance Profile

| Thông tin | Chi tiết |
| --- | --- |
| **Tiêu đề** | Amazon EC2: Loại bỏ Hardcode Access Key và Bảo mật Workload với IAM Instance Profile |
| **Tác giả** | Cao Trần Cát Minh |
| **Ngày đăng** | 10/11/2026 |
| **Cộng đồng** | [AWS Study Group VN](https://www.facebook.com/groups/awsstudygroupfcj) |
| **Chủ đề / Tags** | `#AWS` `#AWSStudyGroup` `#FCAJ` `#CloudSecurity` `#IAM` `#EC2` `#InstanceProfile` `#IMDSv2` |

Một trong những rủi ro bảo mật phổ biến nhất khi mới triển khai ứng dụng trên Amazon EC2 là thói quen tạo IAM User, sinh bộ Access Key tĩnh rồi cấu hình trực tiếp trên máy chủ hoặc đưa thẳng vào biến môi trường.

Vậy làm thế nào để ứng dụng trên EC2 gọi tới các dịch vụ AWS khác một cách an toàn mà không cần lưu trữ bất kỳ khóa tĩnh nào trên ổ cứng?

## 1. Rủi ro khi sử dụng Static Access Key trên EC2

Khi ứng dụng trên EC2 cần tương tác với Amazon S3 hay CloudWatch, việc chạy lệnh `aws configure` hoặc lưu Access Key ID và Secret Access Key trong file cấu hình sẽ tạo ra các thông tin xác thực dài hạn (**long-term credentials**).

- Các bộ khóa tĩnh này **không tự động hết hạn**. Nếu máy chủ bị xâm nhập hoặc mã nguồn vô tình bị đẩy lên các kho lưu trữ công khai như GitHub/GitLab, kẻ tấn công có thể toàn quyền truy cập và trục lợi tài nguyên trong tài khoản AWS của bạn.
- Khi hệ thống mở rộng lên hàng chục máy chủ, việc phải thu hồi, cập nhật và xoay vòng (rotate) khóa thủ công định kỳ hay mỗi khi có thay đổi nhân sự sẽ tạo ra gánh nặng vận hành rất lớn và dễ phát sinh lỗi.

Đây là lý do AWS khuyến nghị loại bỏ hoàn toàn khóa tĩnh trên EC2 và thay thế bằng **IAM Instance Profile**.

## 2. Cơ chế hoạt động của IAM Role và Instance Profile

**IAM Instance Profile** đóng vai trò như một vùng chứa (container) giúp gắn một **IAM Role** trực tiếp vào máy chủ EC2 ngay khi khởi tạo hoặc trong lúc máy chủ đang chạy.

Thay vì sử dụng khóa cố định, cơ chế này hoạt động dựa trên sự kết hợp giữa **AWS Security Token Service (AWS STS)** và **Instance Metadata Service (IMDSv2)**:

- Khi ứng dụng hoặc AWS CLI/SDK trên EC2 thực hiện lời gọi API, nó sẽ tự động truy vấn tới địa chỉ nội bộ `169.254.169.254` thông qua giao thức IMDSv2 để lấy bộ thông tin xác thực tạm thời.
- Bộ thông tin này bao gồm **Access Key ID**, **Secret Access Key** và một **Session Token** có thời hạn sử dụng ngắn.
- Trước khi token hết hạn, hệ thống sẽ tự động yêu cầu AWS STS cấp mới và xoay vòng hoàn toàn ở tầng nền mà không cần khởi động lại ứng dụng hay can thiệp vào mã nguồn.

## 3. Thực thi nguyên tắc quyền tối thiểu (Least Privilege)

Bên cạnh việc tự động xoay vòng khóa, IAM Role giúp kiểm soát chặt chẽ phạm vi quyền hạn của từng máy chủ thông qua các IAM Policy đi kèm.

Thay vì cấp quyền quản trị rộng, bạn chỉ cần định nghĩa đúng các quyền mà ứng dụng trên EC2 thực sự cần, chẳng hạn như chỉ cho phép ghi dữ liệu vào một S3 Bucket cụ thể hoặc đẩy log về một nhóm CloudWatch Logs nhất định.

**Các lợi ích bảo mật cốt lõi:**
- Không lưu trữ thông tin xác thực dài hạn trên ổ đĩa của EC2.
- Tự động cấp phát và làm mới token tạm thời qua AWS STS và IMDSv2.
- Dễ dàng quản lý tập trung: khi cần thay đổi quyền, chỉ cần cập nhật Policy của IAM Role, mọi EC2 gắn Role đó sẽ được áp dụng ngay lập tức.

## 4. Các bước triển khai và kiểm chứng

Quy trình cấu hình chuẩn trên AWS Management Console diễn ra qua 3 bước đơn giản:

1. **Tạo IAM Role:** Truy cập IAM Console, chọn **Create role** với Trusted entity là **AWS service** và Use case là **EC2**. Gắn các quyền cần thiết cho ứng dụng (ví dụ policy thao tác với S3) kèm theo `AmazonSSMManagedInstanceCore` nếu muốn quản trị máy chủ qua **AWS Systems Manager Session Manager** mà không cần mở port 22 (SSH).
2. **Gắn Role vào EC2:** Tại giao diện EC2 Console, chọn máy chủ cần cấp quyền, vào mục **Actions → Security → Modify IAM role**, chọn Role vừa tạo và lưu lại.
3. **Kiểm chứng trên máy chủ:** Kết nối vào EC2 và chạy lệnh `aws sts get-caller-identity`. Nếu kết quả trả về ARN của IAM Role vừa gán mà không cần chạy `aws configure`, hệ thống đã sẵn sàng hoạt động an toàn.

```bash
# Kiểm chứng định danh IAM Role đang gắn trên EC2 (không cần aws configure)
aws sts get-caller-identity

# Kiểm tra lấy token phiên IMDSv2 và truy vấn tên IAM Role gắn với EC2
TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")
curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/iam/security-credentials/
```

## 5. Hình ảnh bài viết & Sơ đồ luồng hoạt động

![Blog 1 - AWS EC2 Instance Profile](/images/3-BlogsPosted/blog1-ec2-instance-profile.jpg)

## Kết luận

Việc chuyển đổi từ Static Access Key sang **IAM Instance Profile** là bước cơ bản nhưng bắt buộc để bảo vệ hạ tầng compute trên AWS. Cơ chế này không chỉ triệt tiêu nguy cơ lộ lọt khóa dài hạn trong mã nguồn mà còn giúp tự động hóa hoàn toàn khâu quản lý định danh cho máy chủ theo chuẩn bảo mật của AWS.

## Tài liệu tham khảo và thực hành
- [AWS IAM User Guide — Using an IAM role to grant permissions to applications running on Amazon EC2 instances](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html)
- [Amazon EC2 User Guide — Configure the Instance Metadata Service (IMDSv2)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html)
- [FCAJ Lab 000048 — IAM Instance Profile & EC2 Security](https://000048.awsfcaj.com/)
