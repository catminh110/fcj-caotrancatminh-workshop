---
title: "Week 7 Worklog"
date: 2026-01-01
weight: 7
chapter: false
pre: " <b> 1.7. </b> "
---

# Week 7 Worklog

## 1. Weekly Objectives
- Complete all guest-facing UI pages for **AUREL · Dining & Wine**.
- Learn user authentication with **Amazon Cognito**, API Gateway JWT Authorizer, and Infrastructure as Code using **AWS SAM**.

## 2. Daily Tasks

| Day | Task Implemented | Start Date (DD/MM/YYYY) | Completion Date (DD/MM/YYYY) | Reference Material |
| --- | --- | --- | --- | --- |
| Monday | • Build the Home (`/`), About (`/about`), and Gallery (`/gallery`) pages with an interactive zoom lightbox dialog | 26/10/2026 | 26/10/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |
| Tuesday | • Build the Menu (`/menu`) page loading 100 dishes from API<br>• Implement accent-insensitive Vietnamese search, category & vegetarian filters, and 12-item pagination | 27/10/2026 | 27/10/2026 | — |
| Wednesday | • Build the Reservation (`/reservation`) and Contact (`/contact`) forms<br>• Enforce strict client & server input validation using Zod | 28/10/2026 | 28/10/2026 | — |
| Thursday | • Study **Amazon Cognito User Pool** and the `USER_PASSWORD_AUTH` flow<br>• Research JWT Authorizer validation on Amazon API Gateway | 29/10/2026 | 29/10/2026 | [HTTP API JWT Authorizer](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html) |
| Friday | • Learn **AWS SAM (Serverless Application Model)**<br>• Start authoring the backend IaC definition in `infra/template.yaml` | 30/10/2026 | 30/10/2026 | — |

## 3. Weekly Achievements
- Completed all guest-facing routes (`/`, `/about`, `/gallery`, `/menu`, `/reservation`, `/contact`) with Zod validation.
- Understood the authentication handshake across Next.js BFF, Amazon Cognito User Pool, and API Gateway HTTP API JWT Authorizer.
- Drafted the initial AWS SAM backend template in `infra/template.yaml`.
