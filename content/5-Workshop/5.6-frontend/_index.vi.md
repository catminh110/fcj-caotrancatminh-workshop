---

title: "Bước 3: Frontend và CI/CD"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 5.6. </b> "

---

## Khởi tạo mã nguồn và triển khai AWS Amplify

Trước hết, bạn đặt sẵn `API_URL`, `COGNITO_CLIENT_ID` và `USER_POOL_ID` lấy từ outputs của stack backend. Nhóm mình hỗ trợ sẵn hai template cho AWS Amplify Hosting (`WEB_COMPUTE`):
- Phương án 1 (CodeCommit riêng tư, khuyên dùng khi chạy lab): [amplify-codecommit.yaml](/files/5-Workshop/cloudformation/amplify-codecommit.yaml) tạo CodeCommit repository từ gói ZIP trên `ARTIFACT_BUCKET` kèm role chỉ đọc cho Amplify.
- Phương án 2 (GitHub Repository): [amplify.yaml](/files/5-Workshop/cloudformation/amplify.yaml) kết nối trực tiếp nhánh `main` trên GitHub bằng `GitHubToken`.

Triển khai theo phương án CodeCommit và Amplify:

```bash
python3 scripts/package-source.py --output ../aurel-codecommit-source.zip
aws s3 cp ../aurel-codecommit-source.zip \
  "s3://$ARTIFACT_BUCKET/source/aurel-lab.zip"

aws cloudformation deploy --stack-name aurel-frontend \
  --template-file infra/amplify-codecommit.yaml \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides SourceBucket="$ARTIFACT_BUCKET" \
    SourceKey=source/aurel-lab.zip ApiUrl="$API_URL" \
    CognitoClientId="$COGNITO_CLIENT_ID" \
    CognitoUserPoolId="$USER_POOL_ID"

aws cloudformation describe-stacks --stack-name aurel-frontend \
  --query 'Stacks[0].Outputs' --output table
```

Tiếp theo, bạn lấy `AppId` và `FrontendOrigin` từ Output, đặt biến `APP_ID` và `FRONTEND_ORIGIN`, rồi cập nhật lại CORS cho API Gateway và S3 trên stack backend cho khớp chính xác (không có dấu `/` cuối) và kích hoạt Amplify build:

```bash
aws cloudformation deploy --stack-name aurel-backend \
  --template-file packaged-backend.yaml \
  --capabilities CAPABILITY_IAM CAPABILITY_AUTO_EXPAND \
  --parameter-overrides FrontendOrigin="$FRONTEND_ORIGIN" \
    SenderEmail="$SENDER_EMAIL"

aws amplify start-job --app-id "$APP_ID" --branch-name main --job-type RELEASE
aws amplify list-jobs --app-id "$APP_ID" --branch-name main --max-results 5
```

> Chỉ xác nhận triển khai xong khi Amplify job đạt `SUCCEED` qua cả ba bước `BUILD`, `DEPLOY` và `VERIFY`. Trong lần triển khai nhóm thực tế, job 5 thành công ở commit `ffe7deaa88b7090ad0f10ca60ed1f86f3cc16d8b`.

## Cấu hình biến môi trường SSR

| Biến môi trường | Nguồn / Quy tắc |
| --- | --- |
| `DATA_MODE` | `aws` |
| `API_BASE_URL`, `NEXT_PUBLIC_API_BASE_URL` | `ApiUrl` từ `aurel-backend`, không slash cuối |
| `COGNITO_CLIENT_ID`, `COGNITO_USER_POOL_ID` | Outputs từ `aurel-backend` |
| `APP_AWS_REGION` | `ap-southeast-1` |
| `APP_ORIGIN` | Origin HTTPS chính xác của frontend Amplify |

Script `scripts/amplify-env.mjs` chỉ ghi danh sách biến hợp lệ vào `.env.production` khi build SSR. Không đưa mật khẩu admin, `SESSION_SECRET` hay AWS credentials vào biến môi trường frontend.

## Cập nhật mã nguồn và xuất bản website báo cáo

`Code.S3` chỉ nạp mã nguồn lúc khởi tạo CodeCommit lần đầu; những lần cập nhật sau bạn chỉ cần push bằng Git lên nhánh `main` với phiên IAM tạm thời để Amplify tự động build.

Website báo cáo và Workshop cá nhân này được mình dựng bằng Hugo (`0.134.3 extended`) với theme `hugo-theme-learn` (submodule) và xuất bản tự động lên GitHub Pages qua workflow `.github/workflows/hugo.yml` mỗi lần push lên nhánh `main`.

## Tài liệu tham khảo
- [AWS Amplify Hosting: Deploying Next.js SSR apps](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html)
- [AWS Amplify: Environment variables for SSR](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-environment-variables.html)
