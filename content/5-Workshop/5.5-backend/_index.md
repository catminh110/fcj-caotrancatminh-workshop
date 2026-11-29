---

title: "Step 2: Deploy the AWS backend"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5.5. </b> "

---

## Create artifact storage and backend stack

The commands below use bash syntax (macOS/Linux/Git Bash/WSL). Replace `SENDER_EMAIL` with an email address you own, deploy into your own lab account, and never commit AWS keys or passwords to source control.

Attached templates: [artifacts.yaml](/files/5-Workshop/cloudformation/artifacts.yaml) · [template.yaml](/files/5-Workshop/cloudformation/template.yaml) · [View on GitHub](https://github.com/ndthuy21/aurel-restaurant/blob/main/infra/template.yaml).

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

> Open your inbox and click the AWS SES verification link created by `EmailIdentity`. `FrontendOrigin=https://pending.invalid` is a placeholder replaced with the real Amplify URL in Step 3.

## Seed menu data and provision admin user

Copy `TableName`, `ApiUrl`, `MediaBucket`, `UserPoolId`, and `CognitoClientId` from your `aurel-backend` stack outputs:

```bash
export TABLE_NAME=YOUR_TABLE_OUTPUT
node dist/seed-aws.mjs
```

`seed-aws.mjs` is idempotent: it inserts missing sample dishes without overwriting edited ones, loading 100 Vietnamese dishes into DynamoDB.

Next, run [bootstrap-admin.py](/files/5-Workshop/scripts/bootstrap-admin.py) to provision the administrator account. It reads the password via `getpass`, skips invitation emails, adds the user to the `admin` group, and sets a permanent password for the BFF Cognito flow:

```bash
python3 bootstrap-admin.py --pool YOUR_USER_POOL_ID --email YOUR_ADMIN_EMAIL
```

## Immediate post-deploy verification

```bash
export API_URL=YOUR_API_URL
curl -i "$API_URL/menu"
curl -i "$API_URL/admin/reservations"
curl -i -X POST "$API_URL/reservations" \
  -H 'Content-Type: application/json' --data '{}'
```

`GET /menu` returns HTTP `200` with 100 items, unauthenticated `GET /admin/reservations` returns HTTP `401`, and `POST /reservations` with `{}` fails Zod validation with HTTP `400`.

> Do not manually create duplicate DynamoDB tables or SES identities outside CloudFormation; when updating `FrontendOrigin` in Step 3, re-deploy the same `packaged-backend.yaml`.
