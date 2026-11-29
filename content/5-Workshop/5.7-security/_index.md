---

title: "Security and well-architected review"
date: 2026-01-01
weight: 7
chapter: false
pre: " <b> 5.7. </b> "

---

## Identity and access control

Guests use public routes for the menu, authorized dish photos, reservations, and contact inquiries. Administrators need an unexpired Cognito access token matching the configured issuer, client ID, and `admin` group.

Access tokens sit in `HttpOnly`, `Secure` (production), `SameSite=Strict` cookies managed by the Next.js BFF alongside `Origin` checks on state-changing requests, never in `localStorage`. Sign-out calls Cognito `GlobalSignOut`, though previously issued JWTs stay valid at API Gateway until expiration (`1 hour`), so instant revocation is not claimed. MFA is currently OFF because challenge UI handling is not wired yet; do not enforce `MFA REQUIRED` before building and testing the TOTP entry flow.

## Runtime IAM review (least privilege)

Lambda's execution role is scoped to the project's DynamoDB table, `uploads/*` and `menu-images/*` in the S3 Media bucket, and the configured SES identity.

The SAM template currently uses `DynamoDBCrudPolicy`, which grants more DynamoDB actions than runtime handlers need. Under least privilege, restrict it to the 5 item actions used by CRUD and `TransactWriteItems` on the exact table ARN:

```json
{
  "Effect": "Allow",
  "Action": [
    "dynamodb:Query",
    "dynamodb:GetItem",
    "dynamodb:PutItem",
    "dynamodb:DeleteItem",
    "dynamodb:UpdateItem"
  ],
  "Resource": "arn:aws:dynamodb:ap-southeast-1:ACCOUNT_ID:table/YOUR_TABLE_NAME"
}
```

`TransactWriteItems` authorizes against those five component item actions. Keep deployment IAM roles separate from runtime execution roles.

## Data protection and networking

Amazon S3 enforces all four Block Public Access settings, SSE-S3 (`AES256`), `BucketOwnerEnforced`, and a bucket policy denying non-TLS (`aws:SecureTransport: false`) requests. Presigned URLs work as bearer tokens until expiration and must stay out of logs and reports.

Amazon DynamoDB enables SSE encryption and Point-in-Time Recovery (PITR), with zero public database passwords. Configuration flows through environment variables and IAM roles; HTTP API access logs record metadata only (`requestId`, `routeKey`, `status`, `latency`), excluding request bodies, emails, phone numbers, `Cookie`, and `Authorization` headers.

## AWS Well-Architected six-pillar review

| Pillar | Current implementation in AUREL | Gaps and next improvements |
| --- | --- | --- |
| Operational Excellence | IaC (SAM/CFN), CI/CD, unit/smoke tests, CloudWatch logs and runbook | Standardize rollback procedures and smaller verified releases |
| Security | Cognito, JWT, `admin` group, `HttpOnly` cookies, private S3, zero hardcoded keys | Enable TOTP MFA, move deploys off root, narrow DynamoDB IAM policy |
| Reliability | DynamoDB transactions and PITR, managed regional services | Add Outbox/SQS/DLQ for email retries, run PITR restore drill |
| Performance Efficiency | WebP imagery, self-hosted fonts, `arm64` Lambda, DynamoDB Query | Run controlled load testing and paginate admin list APIs |
| Cost Optimization | On-Demand DynamoDB, 30-day S3 lifecycle, 14-day log retention | Enable AWS Budget alerts and review monthly actuals |
| Sustainability | Pay-per-use serverless compute, compressed WebP assets, local fonts | Audit idle resources and bandwidth periodically |

## Admin MFA design (proposed)

1. The BFF captures Cognito's auth challenge, stores short-lived challenge state on the server, and renders the TOTP entry or authenticator enrollment step.
2. The BFF submits the user's code through `RespondToAuthChallenge` and sets the session cookie only after Cognito issues valid tokens.
3. Test valid codes, invalid codes, expired challenge sessions, and lost-device recovery on a lab pool before requiring MFA.

## References
- [AWS IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [Service Authorization Reference: Amazon DynamoDB](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazondynamodb.html)
- [Amazon Cognito: RespondToAuthChallenge API](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_RespondToAuthChallenge.html)
