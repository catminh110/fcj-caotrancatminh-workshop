---

title: "Architecture and data flow"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.3. </b> "

---

## AUREL architecture diagram

![AUREL architecture overview in AWS Singapore](/images/5-Workshop/aurel-architecture.jpg)

![Detailed AUREL architecture diagram in AWS Singapore](/images/5-Workshop/aurel-architecture-detail.png)

Diagram sources: [Download XML for submission](/files/5-Workshop/architecture/AUREL-Architecture.xml) · [Download .drawio source](/files/5-Workshop/architecture/AUREL-Architecture.drawio).

Flows 1 and 2 serve the frontend from AWS Amplify Hosting and authenticate staff through Amazon Cognito. Flows 3 and 4 route public API calls straight to API Gateway HTTP API while routing admin calls through the Next.js BFF and JWT Authorizer to AWS Lambda (using its IAM Execution Role). Flows 5 to 7 connect Lambda to Amazon DynamoDB, Amazon SES, and private Amazon S3 Media; Amazon CloudWatch monitors API Gateway and Lambda, as covered in [Section 5.9](../5.9-operations/).

## Guest flow (public)

1. The browser loads HTML, JavaScript, WebP images, and self-hosted fonts from Amplify Hosting over HTTPS.
2. `GET /menu` calls API Gateway directly. Lambda queries the `menu` partition in DynamoDB and returns available dishes (`available = true`).
3. `POST /reservations` validates payloads via Zod, checks consent and honeypot fields, enforces IP/email rate limits, and verifies booking windows in Vietnam time.
4. DynamoDB runs a conditional transaction (`TransactWriteItems`) storing the reservation and incrementing the time-slot `seats` counter (capped at 24 guests per slot). Replaying the same `requestId` UUID returns the existing record without double-counting guests.
5. After the transaction commits, Lambda attempts a receipt email via Amazon SES (within SES sandbox rules). If email delivery fails, the saved reservation remains visible to staff.
6. `POST /contact` writes inquiries to DynamoDB; public endpoints cannot read customer messages.

## Admin and private S3 media flow

Staff sign in over HTTPS through the Next.js BFF (`/api/admin/login`), which calls Cognito `USER_PASSWORD_AUTH` and stores the access token in an `HttpOnly`, `Secure` (production), `SameSite=Strict` cookie. For `/admin/*` requests, the BFF forwards the token in `Authorization`. API Gateway's JWT Authorizer verifies the JWKS signature, issuer, client ID, and expiration, and Lambda checks `token_use=access` plus `admin` group membership.

When staff upload dish images (JPEG, PNG, or WebP up to `2 MB`), Lambda validates the file, writes to the private `menu-images/` S3 prefix, and updates the image version in DynamoDB. Public image requests check dish visibility and return short-lived S3 Presigned GET URLs.

The `/admin/media` utility supports 120s Presigned PUT and 900s Presigned GET URLs under `uploads/`, where a 30-day S3 lifecycle rule deletes old test objects. The bucket keeps all four Block Public Access settings enabled and denies non-TLS (`aws:SecureTransport: false`) requests.

## DynamoDB single-table model

| `pk` | `sk` | Contents and access rules |
| --- | --- | --- |
| `menu` | `<dishId>` | `MenuItem` records; public queries filter to available dishes |
| `reservations` | `<UUID>` | Reservation requests and status (`pending`/`confirmed`/`cancelled`); admin-only |
| `contacts` | `<UUID>` | Contact inquiries; admin-only |
| `slots` | `YYYY-MM-DD#HH:mm` | Slot `seats` counter; conditional update capped at 24 guests |
| `limits` | `<hash>#<time-bucket>` | Rate-limit counters (`30 req/IP/15m`, `5 req/email/15m`) with `expires` TTL |

The table uses `PAY_PER_REQUEST` billing, server-side encryption (SSE), and Point-in-Time Recovery (PITR).

## Service selection and trade-offs

| Service | Rationale | Trade-off |
| --- | --- | --- |
| Amplify Hosting | Managed HTTPS/CDN, Next.js SSR (`WEB_COMPUTE`), Git-triggered builds | Build/SSR quotas and bandwidth billing |
| API Gateway HTTP API | Built-in JWT authorizer, CORS, throttling, low overhead | Does not attach AWS WAF directly like REST APIs |
| AWS Lambda | Automatic scaling, `Node.js 22` on `arm64`, zero server patching | Cold starts, execution timeout, account concurrency quota |
| Amazon DynamoDB | Conditional transactions, on-demand scaling, PITR, native TTL | Requires access-pattern modeling; no SQL joins |
| Amazon Cognito | Managed user pool, `admin` group RBAC, standard JWTs | Enabling MFA requires custom challenge UI flows |
| Amazon S3 | Private media storage, presigned URLs, lifecycle expiration | Presigned URLs act as bearer tokens until expiration |
| Amazon SES | Native AWS SDK integration and pay-per-email pricing | Sandbox rules limit unverified recipients until production access |
| Amazon CloudWatch | Unified logs, metrics, dashboard, and alarms | Requires SNS subscriptions for external email alerts |
| CodeCommit / CFN-SAM | Private source hosting and repeatable IaC deployments | Separate CLI workflow for `aws cloudformation package/deploy` |

Lambda is not placed inside a custom VPC. All dependencies are regional AWS managed services (`ap-southeast-1`) accessed over TLS with IAM and JWT authorization, with no private-subnet database. Adding a VPC solely for extra diagram boxes would introduce unnecessary NAT Gateway or VPC Endpoint charges.

## Deployment flow and proposed evolution

Pushing to `main` triggers Amplify Build for Next.js and the BFF; backend updates deploy via AWS CLI / SAM / CloudFormation with an S3 Artifacts bucket.

Proposed improvements not yet deployed include an Outbox, DynamoDB Streams, Amazon SQS, and DLQ pipeline for email retries, plus REST API with AWS WAF if edge firewall rules are required later.

![Proposed future architecture, not yet deployed](/images/5-Workshop/aurel-proposed-evolution.png)

## References
- [Choose between REST APIs and HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html)
- [HTTP API JWT Authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html)
- [Amazon DynamoDB Transactions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transactions.html)
