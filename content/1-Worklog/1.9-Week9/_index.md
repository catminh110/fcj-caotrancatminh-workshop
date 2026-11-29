---

title: "Week 9 Worklog"
date: 2026-01-01
weight: 9
chapter: false
pre: " <b> 1.9. </b> "

---

## 1. Weekly objectives
- Package the application for production and create automation scripts for Lambda bundling, data seeding, and admin provisioning.
- Deploy the backend stack with **AWS SAM** (`ap-southeast-1`) and host the frontend on **AWS Amplify Hosting**.

## 2. Daily tasks

| Day | Task Implemented | Start Date (DD/MM/YYYY) | Completion Date (DD/MM/YYYY) | Reference Material |
| --- | --- | --- | --- | --- |
| Monday | Build operational scripts: Lambda bundler (`scripts/build-lambda.mjs`), DynamoDB 100-dish seeder (`scripts/seed-aws.mjs`), and Cognito admin creator (`scripts/create-admin.mjs`) | 09/11/2026 | 09/11/2026 | [DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) |
| Tuesday | - Attend the AWS office and check in/out on time<br>- Run `sam validate`, `sam build`, and `sam deploy --guided` with the team to deploy `aurel-backend` to `ap-southeast-1` | 10/11/2026 | 10/11/2026 | [AWS SAM Documentation](https://docs.aws.amazon.com/serverless-application-model/) |
| Wednesday | - Package the production release (`Package AUREL restaurant for production deployment`)<br>- Finalize `amplify.yml` build spec and `infra/amplify.yaml` CloudFormation template | 11/11/2026 | 11/11/2026 | [AWS Amplify Hosting Docs](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html) |
| Thursday | - Connect the repository to **AWS Amplify Hosting** and inject SSR environment variables (`scripts/amplify-env.mjs`)<br>- Update `FrontendOrigin` to configure API Gateway and S3 CORS rules | 12/11/2026 | 12/11/2026 | [AUREL Live Demo](https://main.d2rkhtb7c0k5r7.amplifyapp.com/) |
| Friday | - Verify live site functionality on the Amplify domain<br>- Saturday (`14/11/2026`): Attend the AWS office for check-in, **FCAJ x FPTU Cloud Mastery #1: AI From Scratch**, and team milestone progress review | 13/11/2026 | 14/11/2026 | [AUREL Live Demo](https://main.d2rkhtb7c0k5r7.amplifyapp.com/) |

## 3. Weekly outcomes
- Deployed the `aurel-backend` Serverless stack to `ap-southeast-1` via AWS SAM and seeded 100 dishes into DynamoDB.
- Hosted the Next.js frontend on **AWS Amplify Hosting** with SSR environment variables and matching CORS policies.
- Attended **FCAJ x FPTU Cloud Mastery #1 (AI From Scratch)** and completed the on-site progress review with the team at the AWS office on Saturday (`14/11/2026`).
