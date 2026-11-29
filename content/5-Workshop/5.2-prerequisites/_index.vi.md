---

title: "Điều kiện tiên quyết"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2. </b> "

---

## Tài khoản AWS và quyền truy cập

Để thực hành thuận lợi, bạn cần một tài khoản AWS có quyền tạo CloudFormation stacks và các dịch vụ trong template (`DynamoDB`, `S3`, `Lambda`, `API Gateway`, `Cognito`, `SES`, `Amplify`, `CodeCommit`, `CloudWatch`, `IAM`). Bạn nên ưu tiên AWS IAM Identity Center (SSO) hoặc IAM Role với phiên đăng nhập tạm thời và không tạo access key cho tài khoản root. Phiên triển khai đầu tiên của nhóm mình dùng CLI login tạm thời; khi đưa vào vận hành thực tế nên chuyển sang SSO hoặc role giới hạn quyền.

Bạn cũng cần chuẩn bị một địa chỉ email của chính mình để xác minh Amazon SES và tạo tài khoản admin trên môi trường lab riêng, tránh dùng chung tài nguyên hay tài khoản của bản demo công khai.

## Công cụ cần cài đặt

| Công cụ | Phiên bản / Mục đích |
| --- | --- |
| Node.js | `22.13+` (khuyến nghị nhánh LTS 22) |
| pnpm | `11.25.0` theo trường `packageManager` |
| AWS CLI | `v2`, cấu hình SSO hoặc phiên đăng nhập tạm thời |
| Python | `3.9+` cho script đóng gói source và bootstrap admin |
| Git | Kết nối AWS CodeCommit hoặc GitHub |
| SAM CLI | Tùy chọn (`sam validate` / `sam build`); hướng dẫn chính dùng `aws cloudformation package/deploy` |
| Hugo | `0.134.3` (extended) nếu build website báo cáo cục bộ |

Quy trình đóng gói Lambda của dự án dùng `esbuild` trực tiếp nên không cần Docker.

```bash
node --version
pnpm --version
aws --version
python3 --version
git --version

aws configure sso --profile aurel-lab
aws sso login --profile aurel-lab
export AWS_PROFILE=aurel-lab
export AWS_REGION=ap-southeast-1
aws sts get-caller-identity
```

> Bạn chỉ nên lưu kết quả danh tính tài khoản trên máy cá nhân; nếu đưa vào báo cáo thì cần che Account ID, không chụp hoặc đẩy Access Key, Session Token hay mật khẩu lên GitHub.

## Kiểm tra Quota và Ngân sách

Tài khoản lab mới thường có quota Lambda unreserved concurrency là 10. Bạn lưu ý đừng đặt `ReservedConcurrentExecutions` bằng toàn bộ quota vì AWS yêu cầu giữ lại phần unreserved tối thiểu. Giới hạn throttling mặc định của API Gateway (`10 req/s`, burst `20`) giúp hãm đột biến tải nhưng không thay thế việc kiểm tra quota Lambda. Trước khi chạy lab, bạn nhớ xem lại Service Quotas và thiết lập AWS Budgets theo kế hoạch chi phí mình gợi ý ở [Mục 5.10](../5.10-cost/).

## Tài liệu tham khảo
- [AWS IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [Configuring IAM Identity Center (SSO) in AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html)
