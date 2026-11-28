---
title: "Week 6 Worklog"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 1.6. </b> "
---

# Week 6 Worklog

## 1. Weekly Objectives
- Learn AWS database services (RDS, Aurora, Amazon DynamoDB).
- Design AUREL's DynamoDB Single-Table schema and local JSON adapter (`FileStore`).

## 2. Daily Tasks

| Day | Task Implemented | Start Date (DD/MM/YYYY) | Completion Date (DD/MM/YYYY) | Reference Material |
| --- | --- | --- | --- | --- |
| Monday | • Study Module 5 on relational databases (Amazon RDS, Aurora) and NoSQL (**Amazon DynamoDB**) | 19/10/2026 | 19/10/2026 | [AWS Study Group YouTube](https://www.youtube.com/@AWSStudyGroup) |
| Tuesday | • Learn DynamoDB composite primary key (`pk` + `sk`) modeling<br>• Study Query vs. Scan access patterns and TTL automatic record expiration | 20/10/2026 | 20/10/2026 | — |
| Wednesday | • Research **DynamoDB Transactions** (atomic & conditional writes) to prevent overbooking within the same reservation slot | 21/10/2026 | 21/10/2026 | — |
| Thursday | • Implement the local `FileStore` adapter backed by `.data/aurel.json` so teammates can develop and test UI flows locally | 22/10/2026 | 22/10/2026 | — |
| Friday | • Attend the AWS office and check in/out on time<br>• Finalize the DynamoDB Single-Table design with the team (`menu`, `reservations`, `contacts`, `slots` capped at 24 guests/slot, and TTL-backed `limits`) | 23/10/2026 | 23/10/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |

## 3. Weekly Achievements
- Understood DynamoDB Single-Table design, Query patterns, TTL expiration, and transactional conditional writes.
- Built the local `FileStore` layer so the team can run end-to-end flows locally before cloud deployment.
- Finalized the DynamoDB Single-Table schema across all 5 partitions (`menu`, `reservations`, `contacts`, `slots`, `limits`).
