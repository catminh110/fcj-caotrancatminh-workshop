---

title: "Bước 2: Triển khai backend AWS"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5.5. </b> "

---

## Tạo Artifacts Bucket và Stack Backend

Các lệnh bên dưới viết cho bash (macOS/Linux/Git Bash/WSL; nếu dùng PowerShell bạn đổi cú pháp biến sang `$env:...`). Trước khi chạy, bạn thay `SENDER_EMAIL` bằng email thật của mình, đặt tên stack trên tài khoản lab riêng và không đưa AWS key hay mật khẩu vào mã nguồn.

Template đính kèm: [artifacts.yaml](/files/5-Workshop/cloudformation/artifacts.yaml) · [template.yaml](/files/5-Workshop/cloudformation/template.yaml) · [Xem trên GitHub](https://github.com/ndthuy21/aurel-restaurant/blob/main/infra/template.yaml).

```bash
export AWS_PROFILE=aurel-lab
export AWS_REGION=ap-southeast-1
export SENDER_EMAIL='YOUR_OWN_VERIFIED_EMAIL'

pnpm build:lambda

aws cloudformation deploy --stack-name aurel-artifacts \
  --template-file infra/artifacts.yaml

export ARTIFACT_BUCKET=$(aws cloudformation describe-stacks \
  --stack-name aurel-artifacts \
  --query 'Stacks[0].Outputs[?OutputKey==`BucketName`].OutputValue | [0]' \
  --output text)

aws cloudformation package --template-file infra/template.yaml \
  --s3-bucket "$ARTIFACT_BUCKET" --s3-prefix lambda \
  --output-template-file packaged-backend.yaml

aws cloudformation deploy --stack-name aurel-backend \
  --template-file packaged-backend.yaml \
  --capabilities CAPABILITY_IAM CAPABILITY_AUTO_EXPAND \
  --parameter-overrides FrontendOrigin=https://pending.invalid \
    SenderEmail="$SENDER_EMAIL"

aws cloudformation describe-stacks --stack-name aurel-backend \
  --query 'Stacks[0].Outputs' --output table
```

> Sau khi tạo tài nguyên `EmailIdentity` trên Amazon SES, bạn mở hộp thư để bấm liên kết xác minh địa chỉ gửi từ AWS. Tham số `FrontendOrigin=https://pending.invalid` chỉ là giá trị giữ chỗ ban đầu, mình sẽ thay bằng URL Amplify ở Bước 3.

## Nạp dữ liệu mẫu và tạo tài khoản Admin

Bạn lấy các giá trị `TableName`, `ApiUrl`, `MediaBucket`, `UserPoolId` và `CognitoClientId` từ Outputs của stack `aurel-backend` vừa triển khai:

```bash
export TABLE_NAME=YOUR_TABLE_OUTPUT
node dist/seed-aws.mjs
```

Script `seed-aws.mjs` chỉ chèn thêm những món chưa tồn tại (giữ nguyên các món đã sửa) và nạp đủ 100 món ăn mẫu vào bảng DynamoDB.

Tiếp theo, chạy script [bootstrap-admin.py](/files/5-Workshop/scripts/bootstrap-admin.py) để tạo tài khoản quản trị viên. Script hỏi mật khẩu qua `getpass`, không gửi email mời, thêm user vào nhóm `admin` và đặt mật khẩu vĩnh viễn cho luồng BFF Cognito:

```bash
python3 bootstrap-admin.py --pool YOUR_USER_POOL_ID --email YOUR_ADMIN_EMAIL
```

## Kiểm chứng API ngay sau khi deploy

```bash
export API_URL=YOUR_API_URL
curl -i "$API_URL/menu"
curl -i "$API_URL/admin/reservations"
curl -i -X POST "$API_URL/reservations" \
  -H 'Content-Type: application/json' --data '{}'
```

`GET /menu` phải trả HTTP `200` kèm danh sách 100 món, `GET /admin/reservations` không token phải trả HTTP `401`, và `POST /reservations` với `{}` phải bị Zod từ chối với HTTP `400`.

> Lưu ý nhỏ: bạn không cần tạo thêm bảng DynamoDB hay SES identity thủ công ngoài stack đâu; khi cập nhật `FrontendOrigin` ở Bước 3 mình chỉ cần chạy lại `aws cloudformation deploy` trên cùng `packaged-backend.yaml`.
