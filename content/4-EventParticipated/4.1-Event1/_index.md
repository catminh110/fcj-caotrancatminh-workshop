---
title: "AWS Cloud and AI Day Hanoi - Watch Party"
menuTitle: "Event 1"
date: 2026-09-29
weight: 1
chapter: false
pre: " <b> 4.1. </b> "
---

## Event information

| Field | Details |
| --- | --- |
| **Event Name** | AWS Cloud and AI Day Hanoi - Watch Party (Ho Chi Minh City) |
| **Date & Time** | `29/09/2026` (`08:00 - 17:00`, Tuesday of Week 3 in the OJT term) |
| **Location** | AWS Vietnam Office, 26th Floor, Bitexco Financial Tower, 2 Hai Trieu St., District 1, HCMC *(live Watch Party linked to the main conference at JW Marriott Hotel Hanoi)* |
| **Role** | Attendee |
| **Keynote & Featured Speakers** | **Dr. Werner Vogels** (CTO, Amazon.com), **Eric Yeo** (Country General Manager for Vietnam, Malaysia, and Indochina, AWS), **H.E. Hoang Minh** (Deputy Minister of Science and Technology), **Dr. Jens Lottner** (CEO, Techcombank), **Mai Le** (Director of Product Management, Katalon), alongside AWS Solutions Architects, VPBank, and Cloud Kinetics |

## 1. Event objectives

- Follow how Vietnamese enterprises are adopting Cloud and AI in 2026, especially what it takes to move Generative AI and Agentic AI features out of quick prototypes into real production workloads.
- Connect FPTU x FCAJ interns and developers in Ho Chi Minh City with AWS's annual flagship conference in Hanoi through a live Watch Party at Bitexco Tower.
- Pick up practical architecture ideas on serverless design, data foundations, identity boundaries, and Amazon Bedrock before locking in our final internship project.

## 2. Agenda and core sessions followed

The full-day Hanoi conference paired a morning plenary keynote with partner booths and more than 30 afternoon breakout sessions:

| Time | Session / Block | Key Highlights Recorded |
| --- | --- | --- |
| `07:30 - 09:00` | Registration & Expo | Checked in with my attendee badge (`Attendee`) and set up the **AWS Cloud and AI Day Event App** shown on the hall screen |
| `09:00 - 10:15` | Opening Keynote | **Eric Yeo** shared findings from the Strand Partners study *Unlocking Vietnam's AI Potential 2026*: roughly **26%** of Vietnamese businesses (nearly `245,000` enterprises) have adopted AI, with **78%** expecting revenue gains as Vietnam aims to become an ASEAN AI hub by 2030. **Dr. Werner Vogels** (CTO, Amazon.com) spoke about reliability, observability, and engineering discipline in AI-assisted cloud systems |
| `11:00 - 12:05` | Enterprise Case Study & Agentic AI | **Dr. Jens Lottner** (CEO, Techcombank) outlined Techcombank's move toward an "AI-First Bank" backed by standardized cloud data pipelines. **Mai Le** (Katalon) and AWS specialists led *From Demo to Deployment: Solving Agentic AI's Toughest Challenges*, focusing on automated quality checks, guardrails, and production failure handling |
| `13:10 - 17:00` | Technical Breakout Tracks | Sessions on **Agentic AI**, **Modern Applications** (serverless and container platforms with **VPBank** and **Cloud Kinetics**), analytics foundations, and local AWS infrastructure including the **AWS Local Zone in Hanoi** |

## 3. Personal notes and project carryover

Sitting in the Watch Party during Week 3 of my OJT term made the gap between a local prototype and a production system very clear to me. Listening to both Techcombank's banking case study and Katalon's session on agentic testing, I noticed that the hardest parts of shipping rarely come from calling an API itself. Most failures happen around permission boundaries, input validation, automated regression checks, and knowing what broke after deployment.

Dr. Werner Vogels's point about engineering accountability stuck with me as an AI student too: AI coding tools speed up implementation, yet engineers still own least-privilege IAM policies, service isolation, and cloud cost control. Two days after the Watch Party (`01/10/2026`), when **FantasticFive** met at the office to scope **AUREL · Dining & Wine**, we decided against building a front-end-only mockup and committed to a real **AWS Serverless** stack (`ap-southeast-1`) using DynamoDB Single-Table conditional transactions, Zod request validation, Cognito JWT authorization, and Vitest plus HTTP smoke checks.

## 4. Check-in photo

![Check-in photo at AWS Cloud and AI Day Hanoi - Watch Party in Bitexco HCMC](/images/4-EventParticipated/event1-cloud-ai-day-watch-party.jpg)

*Personal check-in photo holding my attendee badge (`Cao Trần Cát Minh - FPT University - Attendee`) at the HCMC Watch Party on the 26th Floor of Bitexco Financial Tower.*
