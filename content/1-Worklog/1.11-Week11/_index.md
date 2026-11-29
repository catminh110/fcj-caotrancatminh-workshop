---

title: "Week 11 Worklog"
date: 2026-01-01
weight: 11
chapter: false
pre: " <b> 1.11. </b> "

---

## 1. Weekly objectives
- Run full live verification on the deployed AWS stack, validate authorization controls, and inspect operational logs.
- Author detailed content for the Proposal, AWS Workshop modules, Blogs, and Events sections on the report site.

## 2. Daily tasks

| Day | Task Implemented | Start Date (DD/MM/YYYY) | Completion Date (DD/MM/YYYY) | Reference Material |
| --- | --- | --- | --- | --- |
| Monday | Perform full live testing on AWS Amplify: browse 100 dishes, accent-insensitive search, vegetarian filter, reservation submission, and contact form | 23/11/2026 | 23/11/2026 | [AUREL Live Demo](https://main.d2rkhtb7c0k5r7.amplifyapp.com/) |
| Tuesday | - Verify Admin security controls: confirm non-`admin` users and expired tokens receive `401`/`403` from API Gateway/Lambda<br>- Confirm public endpoints cannot read reservation or contact records | 24/11/2026 | 24/11/2026 | [HTTP API JWT Authorizer](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) |
| Wednesday | Inspect Lambda execution logs in **Amazon CloudWatch** and SSR build/runtime logs in **AWS Amplify Console** | 25/11/2026 | 25/11/2026 | [Amazon CloudWatch Docs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) |
| Thursday | Author the Proposal and the **AWS Workshop** sections (Overview, Architecture, SAM/Amplify deployment, Security, Testing, CloudWatch, and Cost) on the portfolio site | 26/11/2026 | 26/11/2026 | [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) |
| Friday | Compile technical blog summaries and attended AWS event notes into the internship report | 27/11/2026 | 27/11/2026 | [AWS Study Group Post](https://www.facebook.com/groups/awsstudygroupfcj/posts/2332479147517044) |

## 3. Weekly outcomes
- Verified stable live operation on AWS Amplify with clean CORS handling and enforced Admin/S3 access boundaries.
- Validated production telemetry across CloudWatch Logs and Amplify SSR logs.
- Completed the Proposal and the main hands-on modules of the AWS Workshop documentation.
