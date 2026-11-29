---
title: "AUREL: Serverless Restaurant Platform"
menuTitle: "Proposal"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

**An AWS Serverless solution for restaurant presentation and reservations**

| Item | Details |
| --- | --- |
| Project title | AUREL: Serverless Restaurant Platform |
| Author / Team | Cao Trần Cát Minh, FantasticFive Team |
| AWS Region | Asia Pacific (Singapore), `ap-southeast-1` |
| Core AWS services | AWS Amplify Hosting, Amazon API Gateway (HTTP API), AWS Lambda, Amazon DynamoDB, Amazon S3, Amazon Cognito, Amazon SES, Amazon CloudWatch, AWS CodeCommit, AWS SAM / CloudFormation |
| Estimated monthly cost | `$12.17/month` (full operating budget), `$6.00/month` (20 modelled usage lines in AWS Pricing Calculator) |
| Live demo | [https://main.d2rkhtb7c0k5r7.amplifyapp.com](https://main.d2rkhtb7c0k5r7.amplifyapp.com) |
| Application repository | [github.com/ndthuy21/aurel-restaurant](https://github.com/ndthuy21/aurel-restaurant) |

## 1. Executive summary

AUREL is a serverless restaurant web application built with a Next.js (App Router, SSR) frontend on AWS Amplify Hosting and an AWS backend using Amazon API Gateway (HTTP API), AWS Lambda, Amazon DynamoDB, Amazon Cognito, Amazon S3, Amazon SES, and Amazon CloudWatch.

The system handles three main needs for a small restaurant: presenting a 100-dish Vietnamese menu with accent-insensitive search, category/vegetarian filters, and a venue gallery; recording reservation requests reliably with UUID deduplication and conditional DynamoDB transactions that enforce per-slot capacity; and protecting staff operations behind Cognito JWT authorization, with dish photo uploads to private S3 and monitoring in CloudWatch.

## 2. Problem statement

| Aspect | Details |
| --- | --- |
| Current challenge | Small restaurants often promote dishes on social media while taking reservations across disconnected chat threads, phone calls, and ad-hoc forms. Staff struggle to track inquiries, guests get no confirmation of receipt, menu updates require manual edits across channels, and concurrent requests risk overbooking time slots. |
| Proposed solution | Bring menu browsing, reservation and contact requests, and staff administration together in one serverless AWS web application backed by DynamoDB Single-Table storage, Cognito JWT access control, and CloudWatch monitoring. The project pairs practical application engineering with cloud operations. |
| Benefits and expected ROI | Pay-per-request billing across Lambda, HTTP API, and DynamoDB On-Demand avoids 24/7 server maintenance; AWS SAM and CloudFormation keep deployments repeatable; fewer reservation requests get lost; and monthly lab operating costs stay low (`$6.00` to `$12.17/month`). |

## 3. Solution architecture

![AUREL architecture diagram in the AWS Singapore Region](/images/2-Proposal/aurel-architecture.jpg)

### Core data and control flows (1 to 7)

1. Guests and staff load the Next.js application over HTTPS from AWS Amplify Hosting.
2. Staff sign in through the Next.js BFF (`/api/admin/login`), which authenticates against Amazon Cognito User Pool (`USER_PASSWORD_AUTH`) and stores the access token in an `HttpOnly`, `Secure`, `SameSite=Strict` cookie.
3. Public API requests (`GET /menu`, `POST /reservations`, `POST /contact`) travel straight from the browser to Amazon API Gateway (HTTP API); `/admin/*` calls pass through the BFF and the JWT Authorizer (`admin` group).
4. API Gateway invokes AWS Lambda (`Node.js 22`, `arm64`, `256 MB`), scoped by an IAM Execution Role restricted to project resources.
5. Lambda reads and writes Amazon DynamoDB (Single-Table `pk`/`sk` with SSE, PITR, and TTL) and issues time-limited S3 Presigned URLs (`PUT`/`GET`) against the private Amazon S3 Media bucket (Block Public Access enabled, non-TLS requests denied).
6. After committing a reservation in DynamoDB, Lambda sends an acknowledgement email through Amazon SES within SES sandbox limits.
7. Amazon CloudWatch collects API Gateway access logs, Lambda logs, dashboard metrics, and 4 alarms. Deployments flow through AWS CodeCommit or GitHub into Amplify Build for the frontend, and through AWS CLI / SAM / CloudFormation with an S3 Artifacts bucket for the backend.

See [Section 5.3: Architecture and data flow](../5-workshop/5.3-architecture/) and [Section 5.9: Logs, metrics, alarms and runbook](../5-workshop/5.9-operations/) for full details.

### AWS services used

AWS Amplify Hosting (`WEB_COMPUTE`) hosts the Next.js 15 SSR application and the BFF cookie session layer. Amazon API Gateway (HTTP API) routes public endpoints, enforces Cognito JWT authorization on `/admin/*`, and applies route throttling (`10 req/s`, burst `20`). AWS Lambda handles Zod validation, reservation transactions, admin CRUD, and S3 presigned URL generation.

Amazon DynamoDB stores `menu`, `reservations`, `contacts`, `slots` (capped at 24 guests per slot), and TTL-backed rate-limit `limits` in a single table. Amazon S3 stores private dish photos (`menu-images/`, plus a 30-day lifecycle rule on `uploads/`) and SAM deployment artifacts. Amazon Cognito handles identity and `admin` group checks, Amazon SES sends reservation receipt emails, Amazon CloudWatch handles logs and alarms, and AWS SAM / CloudFormation with CodeCommit support IaC and CI/CD.

## 4. Technical implementation and scope

The application includes seven pages (`/`, `/about`, `/gallery`, `/menu`, `/reservation`, `/contact`, `/admin`), menu CRUD, reservation status updates, dish photo uploads from the admin dashboard to private S3, and reservation receipt emails within SES sandbox constraints. Online payments, POS integration, physical table layouts, overlapping dining durations, customer accounts, multi-branch support, and a commercial SLA are out of scope.

Excerpt from `infra/template.yaml` (AWS SAM):

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
Description: AUREL regional restaurant API

Resources:
  Table:
    Type: AWS::DynamoDB::Table
    DeletionPolicy: Retain
    Properties:
      BillingMode: PAY_PER_REQUEST
      AttributeDefinitions:
        - { AttributeName: pk, AttributeType: S }
        - { AttributeName: sk, AttributeType: S }
      KeySchema:
        - { AttributeName: pk, KeyType: HASH }
        - { AttributeName: sk, KeyType: RANGE }
      SSESpecification: { SSEEnabled: true }
      PointInTimeRecoverySpecification: { PointInTimeRecoveryEnabled: true }
      TimeToLiveSpecification: { AttributeName: expires, Enabled: true }
```

Backend validation and deployment commands:

```bash
pnpm build:lambda
sam validate --lint --template-file infra/template.yaml
sam build --template-file infra/template.yaml
sam deploy --guided --stack-name aurel-backend --region ap-southeast-1
```

## 5. Timeline and milestones

| Phase | Key deliverables | Status / Milestone |
| --- | --- | --- |
| Phase 1: Local design and development | Pages, `FileStore` service layer, Zod validation, Vitest suite | Verified source and checks (2 to 3 November) |
| Phase 2: AWS deployment | `aurel-artifacts`, `aurel-backend`, `aurel-frontend`, Cognito admin, 100-dish seed | Deployed (3 and 10 November) |
| Phase 3: Content refinement and media uploads | Self-hosted Vietnamese fonts, 100 dishes, venue imagery, S3 photo upload (17 November) | Amplify jobs 3 to 5 succeeded; release `v1.1.0` |
| Phase 4: Documentation, monitoring, and cost | Bilingual report, architecture XML/drawio, CloudWatch observability, Pricing Calculator | Documented in [Section 5: Workshop](../5-workshop/) |
| Phase 5: Review and submission | Bilingual portfolio site, group summary Markdown, architecture XML | Ready prior to `30/11/2026` deadline |

## 6. Budget estimation and attachments

The planning scenario assumes `10,000` visits/month, `100,000` API calls, `100,000` SSR requests, `20 GB` frontend delivery, `256 MB / 200 ms` Lambda executions, `1,000` SES emails, and `5` administrators.

A `VALID` 20-line workload estimate created via the AWS Pricing Calculator API in `ap-southeast-1` (Estimate ID `5c91cb04-0f41-436d-ae5f-72733aa95e31`) totals `$5.996079/month`. Adding operating allowances for the CloudWatch dashboard, extra transfer, CodeCommit, and rounding brings the full operating budget to `$12.17/month`, or `$15.21/month` with a 25% contingency. The estimate is exported as JSON/CSV API outputs in Section 5.10; no public share URL or Console-exported PDF is attached yet.

| AWS service | Modelled Calculator cost (USD/month) |
| --- | ---: |
| AWS Amplify | `$4.419412` |
| Amazon CloudWatch | `$0.578000` |
| Amazon DynamoDB | `$0.493000` |
| Amazon SES | `$0.160000` |
| Amazon API Gateway | `$0.125000` |
| AWS Lambda | `$0.086667` |
| Amazon Cognito | `$0.075000` |
| Amazon S3 | `$0.059000` |
| Total (20 modelled usage lines) | `$5.996079` |

See [Section 5.10: COST estimate and optimisation](../5-workshop/5.10-cost/) for the full rate table, or download the [AUREL Cost Estimate (CSV)](/files/2-Proposal/aurel-cost-estimate.csv) and [AWS Architecture Diagram (XML)](/files/2-Proposal/AUREL-Architecture.xml).

## 7. Risk assessment

| Risk | Impact | Current control and mitigation |
| --- | --- | --- |
| SES Sandbox | Unverified guests cannot receive emails | Persist reservation first, document sandbox limits, request production access for live launch |
| Email failure after DB commit | Reservation saved without notification | Staff still see the request in `/admin`; Outbox + SQS + DLQ pattern proposed for retries |
| Concurrent bookings | Risk of exceeding 24 guests per slot | Conditional DynamoDB transaction (`TransactWriteItems`) increments counter and creates record together |
| API abuse | Higher Lambda/DynamoDB load and cost | Zod validation, honeypot field, TTL rate-limiting (IP/email), and API Gateway throttling (`10 req/s`, burst `20`); no WAF deployed |
| Broad operator permissions | Larger blast radius if credentials leak | Runtime Lambda role is resource-scoped; migrate operator workflows from root to IAM Identity Center or temporary roles |
| Missing evidence | Submission requirements not met | Maintain explicit JSON and screenshot evidence checklist without fabricated claims |
| Retained resources | Ongoing charges after stack deletion | Keep explicit inventory and follow manual cleanup steps for `Retain` buckets/tables in [Section 5.11](../5-workshop/5.11-cleanup/) |

## 8. Expected outcomes

| Objective | Measurable criterion | Verification method |
| --- | --- | --- |
| Restaurant presentation | 7 pages accessible over HTTPS | HTTP status checks and HTML verification |
| Menu | 100 dishes, accent-insensitive search, 12-item pagination | `/menu` API, seed validation, and filter unit tests |
| Reservations | Durable persistence, UUID deduplication, max 24 guests/slot | Service tests, DynamoDB transactions, and live AWS checks |
| Access control | Guests cannot read admin data; access token and `admin` group enforced | Negative tests (`401`/`403`), Cognito, and JWT authorizer |
| Reproducibility | Complete source, lockfile, SAM/CFN templates, and clean-environment guide | Local build and template lint (fresh-account rebuild remains to be verified) |
| Operations | Centralized logs, metrics, 4 alarms, and incident runbook | CloudWatch evidence in [Section 5.9](../5-workshop/5.9-operations/) |

The next load-test target is API `p95` under 2 seconds at `5 req/s` for 5 minutes with fewer than 1% system errors. This is a target for future testing, not a measured achievement.

## References
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
- [AWS Pricing Calculator](https://calculator.aws/)
- [FCAJ HCM Project Guidelines](https://hcm-rules.awsfcaj.com/project)
