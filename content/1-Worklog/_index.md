---
title: "AWS Internship Worklog (12 Weeks)"
menuTitle: "Worklog"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 1. </b> "
---

My weekly log from `14/09/2026` to `04/12/2026` during the FPTU x FCAJ internship, tracking AWS office check-ins, self-paced cloud labs, and how team **FantasticFive** built and shipped **AUREL · Dining & Wine**. Spreadsheet version: [worklog-12-tuan-template.csv](/files/1-Worklog/worklog-12-tuan-template.csv).

## Quick week navigation

<div class="box-grid-4">
  <a class="nav-box" href="1.1-week1/"><div class="nav-box-header"><span class="nav-box-num">W01</span><span class="nav-box-title">Week 1</span></div></a>
  <a class="nav-box" href="1.2-week2/"><div class="nav-box-header"><span class="nav-box-num">W02</span><span class="nav-box-title">Week 2</span></div></a>
  <a class="nav-box" href="1.3-week3/"><div class="nav-box-header"><span class="nav-box-num">W03</span><span class="nav-box-title">Week 3</span></div></a>
  <a class="nav-box" href="1.4-week4/"><div class="nav-box-header"><span class="nav-box-num">W04</span><span class="nav-box-title">Week 4</span></div></a>
  <a class="nav-box" href="1.5-week5/"><div class="nav-box-header"><span class="nav-box-num">W05</span><span class="nav-box-title">Week 5</span></div></a>
  <a class="nav-box" href="1.6-week6/"><div class="nav-box-header"><span class="nav-box-num">W06</span><span class="nav-box-title">Week 6</span></div></a>
  <a class="nav-box" href="1.7-week7/"><div class="nav-box-header"><span class="nav-box-num">W07</span><span class="nav-box-title">Week 7</span></div></a>
  <a class="nav-box" href="1.8-week8/"><div class="nav-box-header"><span class="nav-box-num">W08</span><span class="nav-box-title">Week 8</span></div></a>
  <a class="nav-box" href="1.9-week9/"><div class="nav-box-header"><span class="nav-box-num">W09</span><span class="nav-box-title">Week 9</span></div></a>
  <a class="nav-box" href="1.10-week10/"><div class="nav-box-header"><span class="nav-box-num">W10</span><span class="nav-box-title">Week 10</span></div></a>
  <a class="nav-box" href="1.11-week11/"><div class="nav-box-header"><span class="nav-box-num">W11</span><span class="nav-box-title">Week 11</span></div></a>
  <a class="nav-box" href="1.12-week12/"><div class="nav-box-header"><span class="nav-box-num">W12</span><span class="nav-box-title">Week 12</span></div></a>
</div>

## 12-week summary

| Week | Weekly Objectives | Key Outcomes | Details |
| --- | --- | --- | --- |
| Week 1 | Read AWS HCM rules, form a project team, create AWS & FCAJ accounts | Activated AWS/FCAJ accounts, formed a 4-member team, set up local workspace | [Week 1](1.1-week1/) |
| Week 2 | On-site AWS onboarding (`21/09`), claim $200 credit, set up IAM/Budgets/CLI & Module 1 | Finished 5 tasks for $200 credit, configured IAM User/MFA, Budgets, AWS CLI & Module 1 | [Week 2](1.2-week2/) |
| Week 3 | Study AWS networking (VPC, IGW/NAT, SG/NACL), Watch Party (`29/09`) & pick project (`01/10`) | Finished VPC/Peering labs, deleted lab resources & chose **AUREL · Dining & Wine** | [Week 3](1.3-week3/) |
| Week 4 | Study Compute services (EC2, ALB, Auto Scaling, Lambda/API Gateway) & check-in (`05/10`) | Practiced EC2/User Data, picked Serverless for AUREL & listed core user flows | [Week 4](1.4-week4/) |
| Week 5 | Study Storage (EBS/EFS/S3), S3 Presigned URLs, check-in (`14/10`) & scaffold AUREL | Practiced S3/Presigned URLs, initialized Next.js 15 dark/gold app, 100 dishes & Proposal draft | [Week 5](1.5-week5/) |
| Week 6 | Study Databases (RDS, DynamoDB), Single-Table design, check-in (`23/10`) & Meet Up (`24/10`) | Built local `FileStore` (`.data/aurel.json`) and locked DynamoDB Single-Table schema (`pk`/`sk`, TTL) | [Week 6](1.6-week6/) |
| Week 7 | Build AUREL guest pages & study Cognito User Pool, JWT Authorizer, AWS SAM | Built `/`, `/about`, `/gallery`, `/menu`, `/reservation`, `/contact` with Zod & drafted `infra/template.yaml` | [Week 7](1.7-week7/) |
| Week 8 | Build Lambda backend, `DynamoStore`, Cognito BFF, SES, CloudWatch & check-in (`04/11`) | Finished Lambda/DynamoDB APIs, Cognito `HttpOnly` `admin` auth, SES emails & rate limits | [Week 8](1.8-week8/) |
| Week 9 | Package release build, deploy SAM (`10/11`), connect Amplify Hosting, attend Cloud Mastery #1 & review (`14/11`) | Deployed `aurel-backend` (`ap-southeast-1`), launched Amplify app, attended AI From Scratch & office review | [Week 9](1.9-week9/) |
| Week 10 | Private S3 photo uploads, project docs, Vitest/smoke tests, check-in (`17/11`) & `#SCDVN2026` | Shipped S3 uploads, `docs/guide.md`, CodeCommit path, passed `pnpm check` & `pnpm test:smoke` | [Week 10](1.10-week10/) |
| Week 11 | Live AWS verification, RBAC/CloudWatch log checks & Proposal/Workshop/Blog writing | Verified live Amplify site, RBAC/CORS/CloudWatch logs & wrote Proposal, Workshop, Blogs | [Week 11](1.11-week11/) |
| Week 12 | Document AWS cleanup, synchronize bilingual Hugo pages & rehearse final OJT defense | Verified `Retain` cleanup steps, published GitHub Pages & rehearsed final presentation | [Week 12](1.12-week12/) |
