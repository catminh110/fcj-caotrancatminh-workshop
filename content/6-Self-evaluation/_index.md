---
title: "Self-Assessment"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 6. </b> "
---

Looking back at my 12 weeks in the FCAJ program (`14/09/2026` to `14/12/2026`), I rated myself across the 12 internship criteria based on my lab work, contributions to **AUREL · Dining & Wine**, and community participation.

## Internship summary

| Field | Details |
| --- | --- |
| **Organization** | FPTU x FCAJ OJT |
| **Position** | Workforce Bootcamp - First Cloud AI Journey |
| **Duration** | `14/09/2026` to `14/12/2026` |
| **Main Topic** | AUREL: Serverless Restaurant Platform |
| **Key Skills** | AWS Serverless architecture and deployment (`Lambda`, `API Gateway HTTP API`, `DynamoDB Single-Table`, `S3 Presigned URL`, `Cognito JWT`, `SES`, `Amplify Hosting`), Infrastructure as Code (`AWS SAM / CloudFormation`), automated testing (`Vitest`, HTTP smoke tests), and bilingual documentation |

## Evaluation criteria (12 items)

| No. | Criteria | Description | Good | Fair | Average | Specific Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Professional knowledge & skills** | Understanding of the field, practical application, tool proficiency, work quality | ☐ | ☑ | ☐ | I can now work comfortably with core AWS services (`IAM`, `VPC`, `EC2`, `S3`, `Lambda`, `DynamoDB`, `Cognito`, `Amplify`) and used them to ship AUREL, though I rated myself Fair because I still have limited experience tuning large production systems under heavy traffic. |
| 2 | **Ability to learn** | Absorbing new cloud technologies and learning speed | ☑ | ☐ | ☐ | Starting from basic AWS Console navigation in Week 1, I picked up AWS SAM templates, DynamoDB Single-Table access patterns, `HttpOnly` cookie sessions in Next.js BFF, and new AWS AI Agent tools quickly over the term. |
| 3 | **Proactiveness** | Taking initiative and researching solutions independently | ☑ | ☐ | ☐ | When my new AWS account was temporarily suspended during Visa verification in Week 1, I went to the bank for a statement and resolved the AWS Support ticket right away. I also finished labs independently, wrote community blogs, and raised my hand during Q&A at both the `24/10` Meet Up and `#SCDVN2026`. |
| 4 | **Sense of responsibility** | Completing assigned tasks on time with high quality | ☑ | ☐ | ☐ | I kept all 12 weekly worklogs up to date, delivered my share of AUREL tasks on schedule, and checked every lab stack after practice (especially `DeletionPolicy: Retain` buckets and tables) so no stray AWS charges remained. |
| 5 | **Discipline** | Adhering to schedules, rules, and workflows | ☑ | ☐ | ☐ | I followed check-in/check-out schedules at Bitexco Floor 26, enabled root MFA and AWS Budgets alerts during Week 1 setup, kept secrets out of Git, and respected our team's branching rules. |
| 6 | **Progressive mindset** | Openness to feedback and continuous improvement | ☐ | ☑ | ☐ | Whenever mentors, admins, or teammates pointed out gaps in our code or report wording, I took notes and fixed them right away; still, there were times I spent too long debugging alone before asking for a second pair of eyes. |
| 7 | **Communication** | Presenting ideas and reporting progress clearly | ☐ | ☑ | ☐ | Day-to-day team updates, bilingual workshop writing, and short live Q&A answers went well for me, though I still want more practice delivering longer formal architecture presentations in front of large rooms. |
| 8 | **Teamwork** | Collaborating effectively with mentors and peers | ☑ | ☐ | ☐ | Working with **FantasticFive** felt natural from our `01/10` scoping meeting at the office through agreeing on DynamoDB keys and API contracts, cross-testing, recording the demo video, and reviewing final docs. |
| 9 | **Professional conduct** | Respecting colleagues, partners, and the work environment | ☑ | ☐ | ☐ | At the Bitexco Floor 26 office and during community events, I stayed polite, punctual, and respectful toward mentors, admins, guest speakers, and fellow OJT students. |
| 10 | **Problem-solving skills** | Identifying root causes, proposing architecture/technical solutions | ☐ | ☑ | ☐ | I learned how to trace practical cloud bugs through logs (`CORS` mismatches, moving Cognito tokens into BFF cookies, `SES` sandbox limits, new-account `Lambda` quotas), while still needing more exposure to high-concurrency bottlenecks. |
| 11 | **Contribution to project/team** | Deliverable impact, initiative, and team contribution | ☑ | ☐ | ☐ | Alongside building, testing, and writing the bilingual Workshop guide for AUREL, I published technical posts on AWS Study Group and showed up actively at FCAJ community events. |
| 12 | **Overall** | Overall evaluation of the internship period | ☑ | ☐ | ☐ | Across the 12 weeks, I moved from classroom theory to deploying and verifying a live serverless web application on AWS while building lasting connections in the student cloud community. |

## Areas for improvement

1. Connect my Artificial Intelligence major (`Amazon Bedrock` and `Agentic AI` workflows) directly with the AWS Serverless stack I practiced this term, and prepare for AWS certification exams next semester.
2. Run proper load tests, `PITR` restore drills, and latency profiling on higher-concurrency workloads rather than stopping at functional smoke checks.
3. Practice presenting architecture trade-offs aloud in both Vietnamese and English so I can speak with steadier pacing during formal reviews.
