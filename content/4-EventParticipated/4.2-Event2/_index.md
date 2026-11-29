---
title: "First Cloud AI Journey: Weekly Meet Up 24/10"
menuTitle: "Event 2"
date: 2026-10-24
weight: 2
chapter: false
pre: " <b> 4.2. </b> "
---

## Event information

| Field | Details |
| --- | --- |
| **Event Name** | First Cloud AI Journey: Weekly Meet Up 24/10 |
| **Date & Time** | `24/10/2026` (`09:00 - 12:05`, Saturday of Week 6 in the OJT term) |
| **Location** | AWS Vietnam Office, 26th Floor, Bitexco Financial Tower, 2 Hai Trieu St., District 1, HCMC |
| **Role** | Attendee (participated in the live closing Q&A quiz and won an AWS Student Builder Group cap) |
| **Speakers** | **Kiet Tran** (AI Engineer, Re AI), **Long** (Cloud Engineer, Steam Solutions), **Thinh** (Cloud & Security Engineer, Steam Solutions), **Nguyen Xuan An / Sona** (FPT Software & Leader, AWS Student Builder Group HCMUTE), **Hieu Nghia** (Leader, AWS Student Builder Group HCMUT) & **Khoa** (Technical Lead, ACB) |
| **Livestream Recording** | [AWS Study Group Livestream (24/10/2026)](https://www.youtube.com/watch?v=dJiP5890kTg) |

## 1. Event objectives

- See how local engineering teams deploy **AI Agents** on AWS across Voice AI contact centers, multi-account governance, automated application security review, **Amazon Bedrock AgentCore**, and spec-driven workflows with **AWS Kiro**.
- Hear practical latency numbers, cost figures, and security pitfalls from engineers running customer workloads in Vietnam.
- Join live Q&A discussions with FCAJ mentors and student leaders from **AWS Student Builder Group** chapters in Ho Chi Minh City.

## 2. Summary of the technical sessions

| Timestamp | Speaker & Topic | Key Highlights |
| --- | --- | --- |
| `00:00:16 - 00:40:51` | **Kiet Tran (Re AI)**<br>*Voice AI / Voice Agents for Contact Centers & Automated Screening* | Compared three voice architectures: **Cascade** (`ASR/STT -> NLU/LLM -> TTS`, easiest to tune for Vietnamese pronunciation, measured around `1.8s` turnaround latency), **Speech-to-Speech**, and **Full Duplex**. Walked through call handling (`SIP Server -> WebRTC/UDP -> Noise Cancel -> VAD -> STT -> LLM -> Guardrails -> TTS`), Multi-AZ GPU deployment over AWS PrivateLink, and a live AI recruiter phone interview demo (about `3,000 VND/call`). |
| `00:40:53 - 01:00:52` | **Long (Steam Solutions)**<br>*Multi-Account Resource Sharing with AWS RAM in AWS Organizations* | Showed how **AWS Resource Access Manager (RAM)** shares 40+ resource types (VPC Subnets, Reserved EC2 Instances, security/AI assets) with zero extra service charge. Covered pairing IAM policies with organizational permission guardrails inside a **Landing Zone** (`Infrastructure`, `Security`, `Workload OUs`), aligning `AZ ID`s in Terraform/CloudFormation to prevent cross-AZ transfer fees, and auditing via **AWS CloudTrail**. |
| `01:00:59 - 01:41:16` | **Thinh (Steam Solutions)**<br>*Automated App Security with AWS Security Agent* | Covered **Design Security Review** (reviewing Terraform/architecture for flaws such as internet-facing EC2 in public subnets), **Code Security Review** (repository-wide context scanning directly on GitHub/GitLab PRs), and **On-Demand Penetration Testing** (authenticated user simulation, attack graph exploration, risk-scored findings with reproduction steps; strictly for `SIT/UAT`, never `production`). Q&A reinforced the **Shared Responsibility Model** and avoiding leaked API keys or public S3 buckets. |
| `01:41:17 - 02:11:44` | **Nguyen Xuan An / Sona (FPT Software & HCMUTE)**<br>*Amazon Bedrock AgentCore (Runtime & Memory)* | Introduced how **Bedrock AgentCore** moves agent prototypes to production via **AgentCore Runtime** (serverless microVMs on EC2 Spot instances isolated per `Session ID`, built from Docker/ZIP via CodeBuild & ECR) and **AgentCore Memory** combining synchronous **Short-term Memory** (with session branching) and asynchronous **Long-term Memory** (*Summary*, *User Preference*, *Semantic*, *Episodic*), framed around *"Learn, Build, Share"*. |
| `02:11:54 - 02:58:15` | **Hieu Nghia (HCMUT) & Khoa (Tech Lead, ACB)**<br>*Spec-Driven Development & 24/7 AI Agents with AWS Kiro* | Walked through the **AWS Kiro** ecosystem (5 clients: IDE, CLI, Web/Cloud, autonomous EC2 workflows, Mobile beta), **Spec-Driven Development** (`plan -> design -> tasks`), **Steering** rules, context auto-compaction, destructive-command guardrails, and chat secret masking. Khoa ran a live demo connecting Kiro on EC2 to **Telegram**: 5-minute AWS health checks, 6:00 AM AI digests, generated analytics dashboards, and automated GitHub PR reviews catching `PII` exposure. |

## 3. Live Q&A interaction and project takeaways

During the closing Q&A quiz (`02:54:46 - 02:58:00` in the livestream) for the final **AWS Student Builder Group** cap, the speaker asked the audience to name three AI models supported inside AWS Kiro that come from *different model providers*, rather than counting variants within the same family like Opus, Sonnet, and Haiku. I raised my hand, answered into the microphone alongside the speaker's prompts across separate provider families (Anthropic Claude, OpenAI models, and multi-provider models such as Kimi 2.5 / DeepSeek), and took home the AWS cap.

On the technical side, the **AWS Security Agent** session and Khoa's **Kiro PR review** demo stood out most because they showed how fast AI-written code can introduce leaked credentials, exposed `PII`, or open S3 buckets when nobody checks boundaries before merging. Heading into Weeks 7 and 8 to implement **AUREL · Dining & Wine**, our team applied those exact checks: keeping secrets out of client-side environment bundles, enabling all 4 Block Public Access flags on our S3 media bucket, limiting API logs to request metadata without guest emails, phone numbers, or `Authorization` headers, and validating inputs with Zod on both the Next.js frontend and Lambda handlers.

## 4. Check-in photo and AWS cap prize

![Check-in with the AWS Student Builder Group cap prize at Weekly Meet Up 24/10](/images/4-EventParticipated/event2-weekly-meetup-24-10.jpg)

*My check-in photo at the AWS office (26th Floor, Bitexco Tower) holding the **AWS Student Builder Group** cap won during the closing Q&A session.*

## 5. Full livestream recording

<div style="margin: 1rem 0 1.5rem 0">
  <iframe src="https://www.youtube.com/embed/dJiP5890kTg" title="First Cloud AI Journey: Weekly Meet Up 24/10" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen style="display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:4px"></iframe>
</div>

Original YouTube stream: [First Cloud AI Journey: Weekly Meet Up 24/10 (AWS Study Group)](https://www.youtube.com/watch?v=dJiP5890kTg)
