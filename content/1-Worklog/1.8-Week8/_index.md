---

title: "Week 8 Worklog"
date: 2026-01-01
weight: 8
chapter: false
pre: " <b> 1.8. </b> "

---

## 1. Weekly objectives
- Implement the **AWS Lambda** backend handler and **Amazon DynamoDB** storage adapter (`DynamoStore`).
- Integrate **Amazon Cognito** admin authentication, **Amazon SES** notifications, and **Amazon CloudWatch** observability.

## 2. Daily tasks

| Day | Task Implemented | Start Date (DD/MM/YYYY) | Completion Date (DD/MM/YYYY) | Reference Material |
| --- | --- | --- | --- | --- |
| Monday | - Build the `DynamoStore` adapter for Amazon DynamoDB<br>- Enforce conditional reservation transactions capped at 24 guests per time slot and UUID idempotency | 02/11/2026 | 02/11/2026 | [DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) |
| Tuesday | Implement the Lambda handler (`src/aws/handler.ts`) serving public routes (`GET /menu`, `POST /reservations`, `POST /contact`) and `/admin/*` endpoints | 03/11/2026 | 03/11/2026 | [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) |
| Wednesday | - Attend the AWS office and check in/out on time<br>- Collaborate with the team to integrate **Amazon Cognito** login via Next.js BFF (`/api/admin/*`) storing access tokens in `HttpOnly` cookies and enforcing the `admin` group gate | 04/11/2026 | 04/11/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |
| Thursday | - Integrate **Amazon SES** in Lambda to send reservation acknowledgment emails<br>- Handle email delivery failures gracefully without rolling back saved reservations | 05/11/2026 | 05/11/2026 | [Amazon SES Developer Guide](https://docs.aws.amazon.com/ses/latest/dg/Welcome.html) |
| Friday | - Configure API rate limiting (30 requests/IP/15 min and 5 requests/email/15 min)<br>- Set up structured logging and metrics monitoring in **Amazon CloudWatch** | 06/11/2026 | 06/11/2026 | [Amazon CloudWatch Docs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) |

## 3. Weekly outcomes
- Completed `DynamoStore` and the Lambda handler supporting both guest routes and `admin`-gated endpoints.
- Integrated Cognito BFF authentication with `HttpOnly` cookies and automated SES acknowledgment emails.
- Added TTL-backed rate limiting and CloudWatch logging for operational visibility.
