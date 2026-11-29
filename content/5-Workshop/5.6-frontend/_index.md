---

title: "Step 3: Frontend and CI/CD"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 5.6. </b> "

---

## Initialize source repository and deploy Amplify Hosting

Set `API_URL`, `COGNITO_CLIENT_ID`, and `USER_POOL_ID` from your backend stack outputs. Two CloudFormation templates handle AWS Amplify Hosting (`WEB_COMPUTE`):
- Option 1 (Private CodeCommit, recommended for lab isolation): [amplify-codecommit.yaml](/files/5-Workshop/cloudformation/amplify-codecommit.yaml) creates a private CodeCommit repository seeded from a ZIP in `ARTIFACT_BUCKET` with a read-only IAM role for Amplify.
- Option 2 (GitHub Repository): [amplify.yaml](/files/5-Workshop/cloudformation/amplify.yaml) connects directly to a GitHub `main` branch via a `NoEcho` `GitHubToken`.

Deploying with CodeCommit and Amplify:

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

Capture `AppId` and `FrontendOrigin` from the stack outputs, update API Gateway and S3 CORS on the backend stack (with no trailing slash), and start the Amplify release build:

```bash
aws cloudformation deploy --stack-name aurel-backend \
  --template-file packaged-backend.yaml \
  --capabilities CAPABILITY_IAM CAPABILITY_AUTO_EXPAND \
  --parameter-overrides FrontendOrigin="$FRONTEND_ORIGIN" \
    SenderEmail="$SENDER_EMAIL"

aws amplify start-job --app-id "$APP_ID" --branch-name main --job-type RELEASE
aws amplify list-jobs --app-id "$APP_ID" --branch-name main --max-results 5
```

> Confirm the Amplify job reaches `SUCCEED` across `BUILD`, `DEPLOY`, and `VERIFY`. In the group deployment, job 5 succeeded at commit `ffe7deaa88b7090ad0f10ca60ed1f86f3cc16d8b`.

## SSR environment variables

| Variable | Source / Rule |
| --- | --- |
| `DATA_MODE` | `aws` |
| `API_BASE_URL`, `NEXT_PUBLIC_API_BASE_URL` | `ApiUrl` from `aurel-backend`, no trailing slash |
| `COGNITO_CLIENT_ID`, `COGNITO_USER_POOL_ID` | Outputs from `aurel-backend` |
| `APP_AWS_REGION` | `ap-southeast-1` |
| `APP_ORIGIN` | Exact Amplify frontend origin |

`scripts/amplify-env.mjs` writes only the allowlisted runtime variables into `.env.production` during SSR builds. Never place admin passwords, `SESSION_SECRET`, or AWS credentials in Amplify frontend environment variables.

## Source updates and portfolio hosting

`Code.S3` seeds CodeCommit only when the repository is first created; later updates push via Git to `main` using temporary IAM credentials so Amplify triggers automatic builds.

This personal portfolio and workshop site uses Hugo (`0.134.3 extended`) with the `hugo-theme-learn` submodule and publishes to GitHub Pages via `.github/workflows/hugo.yml` on pushes to `main`.

## References
- [AWS Amplify Hosting: Deploying Next.js SSR apps](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html)
- [AWS Amplify: SSR Environment Variables](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-environment-variables.html)
