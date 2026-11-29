---

title: "Overview and success criteria"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.1. </b> "

---

## Product and users

AUREL is an illustrative restaurant brand using a dark/gold interface. Guests can browse 100 Vietnamese dishes, inspect attributed venue imagery, and send reservation or contact requests. Staff with Amazon Cognito accounts in the `admin` group manage records from the dashboard.

New reservations start as `pending` until staff confirm or cancel them manually. A successful submission means the request is stored in the database, not that a table is confirmed.

## Technology stack

The frontend and BFF run Next.js `15.5.28`, React `19`, TypeScript, Tailwind CSS, Zod, and AWS SDK v3 on Node.js `22` with `pnpm 11.25.0`, hosted on AWS Amplify Hosting (`WEB_COMPUTE`). Compute and routing use AWS Lambda (`arm64`, `256 MB`, `20s` timeout) behind Amazon API Gateway HTTP API in `ap-southeast-1` (Singapore). Persistence and operations use Amazon DynamoDB (`PAY_PER_REQUEST`, SSE, PITR, TTL), private Amazon S3, Amazon Cognito User Pool, Amazon SES, Amazon CloudWatch, and AWS CodeCommit.

## Workshop deliverables

- Seven web pages connected over HTTPS to an AWS serverless backend.
- A 100-dish menu with self-hosted WebP assets and explicit image licensing and attribution.
- Separate public routes and Cognito JWT-protected admin endpoints.
- Conditional DynamoDB transactions enforcing a 24-guest slot cap and UUID idempotency.
- IaC templates (SAM/CloudFormation), build/deploy instructions, validation checks, observability, cost estimates, and cleanup steps.

## Important boundaries before starting

Amazon SES stays in sandbox mode, admin MFA challenge handling is not yet built in the UI, and an asynchronous Outbox/SQS queue is proposed rather than deployed. Slot capacity tracks guests per arrival slot without physical table assignments or overlapping dining durations.

Venue gallery photos are attributed reference images rather than a real commercial restaurant. Dish photo uploads write to private S3 and display via presigned GET URLs for authorized dishes. Performance targets and extended architecture diagrams are marked as proposed future work.
