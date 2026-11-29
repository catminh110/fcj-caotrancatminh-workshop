---
title: "AWS Cloud Workshop: Build a reproducible serverless restaurant application"
menuTitle: "Workshop"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5. </b> "
---

| Item | Details |
| --- | --- |
| Workshop title | AUREL: Serverless Restaurant Platform |
| Author / Team | Cao Trần Cát Minh, FantasticFive Team |
| AWS Region | Asia Pacific (Singapore), `ap-southeast-1` |
| Primary AWS services | AWS Amplify Hosting, Amazon API Gateway (HTTP API), AWS Lambda, Amazon DynamoDB, Amazon S3, Amazon Cognito, Amazon SES, Amazon CloudWatch, AWS CodeCommit, AWS SAM / CloudFormation |
| Live demo | [https://main.d2rkhtb7c0k5r7.amplifyapp.com](https://main.d2rkhtb7c0k5r7.amplifyapp.com) |
| Demo video (YouTube) | [FantasticFive AWS Project Demo (4m21s)](https://youtu.be/_Dpp0RJAG_w) |
| Application source | [github.com/ndthuy21/aurel-restaurant](https://github.com/ndthuy21/aurel-restaurant) |

## Overview

This workshop walks through the live AUREL · Dining & Wine application on AWS. It covers prerequisites, architecture, local checks, SAM/CloudFormation backend deployment, Amplify Hosting frontend CI/CD, Well-Architected security review, CloudWatch observability, AWS Pricing Calculator COST modeling, and safe cleanup of `Retain`-protected resources.

## Workshop modules (5.1 to 5.14)

<div class="box-grid">
  <a class="nav-box" href="5.1-overview/">
    <div class="nav-box-header"><span class="nav-box-num">5.1</span><span class="nav-box-title">Overview &amp; Criteria</span></div>
    <p class="nav-box-desc">Product scope, target users, tech stack, deliverables, and known boundaries.</p>
  </a>
  <a class="nav-box" href="5.2-prerequisites/">
    <div class="nav-box-header"><span class="nav-box-num">5.2</span><span class="nav-box-title">Prerequisites</span></div>
    <p class="nav-box-desc">AWS account permissions, IAM/SSO setup, CLI/Node/pnpm tools, and service quotas.</p>
  </a>
  <a class="nav-box" href="5.3-architecture/">
    <div class="nav-box-header"><span class="nav-box-num">5.3</span><span class="nav-box-title">Architecture &amp; Data Flow</span></div>
    <p class="nav-box-desc">AWS architecture diagram, guest/admin/S3 Presigned URL flows, and DynamoDB single-table model.</p>
  </a>
  <a class="nav-box" href="5.4-local/">
    <div class="nav-box-header"><span class="nav-box-num">5.4</span><span class="nav-box-title">Step 1: Local Setup &amp; Checks</span></div>
    <p class="nav-box-desc">Local source setup, FileStore environment, Vitest checks, build, and HTTP smoke suite.</p>
  </a>
  <a class="nav-box" href="5.5-backend/">
    <div class="nav-box-header"><span class="nav-box-num">5.5</span><span class="nav-box-title">Step 2: Deploy AWS Backend</span></div>
    <p class="nav-box-desc">Deploy CloudFormation/SAM stacks, seed 100 dishes, create Cognito admin, and verify APIs.</p>
  </a>
  <a class="nav-box" href="5.6-frontend/">
    <div class="nav-box-header"><span class="nav-box-num">5.6</span><span class="nav-box-title">Step 3: Frontend &amp; CI/CD</span></div>
    <p class="nav-box-desc">Deploy Amplify Hosting, synchronize CORS/APP_ORIGIN, and configure SSR environment variables.</p>
  </a>
  <a class="nav-box" href="5.7-security/">
    <div class="nav-box-header"><span class="nav-box-num">5.7</span><span class="nav-box-title">Security &amp; Well-Architected</span></div>
    <p class="nav-box-desc">HttpOnly cookies, JWT Authorizer, least-privilege IAM review, private S3, and all 6 pillars.</p>
  </a>
  <a class="nav-box" href="5.8-validation/">
    <div class="nav-box-header"><span class="nav-box-num">5.8</span><span class="nav-box-title">Testing &amp; Validation</span></div>
    <p class="nav-box-desc">Automated/AWS checks, reproducible negative requests (400/401), and load/PITR test plans.</p>
  </a>
  <a class="nav-box" href="5.9-operations/">
    <div class="nav-box-header"><span class="nav-box-num">5.9</span><span class="nav-box-title">Logs, Metrics &amp; Runbook</span></div>
    <p class="nav-box-desc">CloudWatch dashboard, 4 metric alarms, HTTP API access logs, and incident runbook.</p>
  </a>
  <a class="nav-box" href="5.10-cost/">
    <div class="nav-box-header"><span class="nav-box-num">5.10</span><span class="nav-box-title">COST &amp; Optimisation</span></div>
    <p class="nav-box-desc">Detailed budget ($12.17/mo), AWS Pricing Calculator API output ($6.00/mo), and cost controls.</p>
  </a>
  <a class="nav-box" href="5.11-cleanup/">
    <div class="nav-box-header"><span class="nav-box-num">5.11</span><span class="nav-box-title">Resource Cleanup</span></div>
    <p class="nav-box-desc">Ordered stack deletion and safe manual removal of DeletionPolicy: Retain resources.</p>
  </a>
  <a class="nav-box" href="5.12-demo/">
    <div class="nav-box-header"><span class="nav-box-num">5.12</span><span class="nav-box-title">Demo &amp; Evidence</span></div>
    <p class="nav-box-desc">Live production app, FantasticFive YouTube demo, presentation script, and JSON evidence.</p>
  </a>
  <a class="nav-box" href="5.13-reflection/">
    <div class="nav-box-header"><span class="nav-box-num">5.13</span><span class="nav-box-title">Troubleshooting &amp; Lessons</span></div>
    <p class="nav-box-desc">Eight real technical issues resolved, transferable engineering lessons, and prioritized roadmap.</p>
  </a>
  <a class="nav-box" href="5.14-submission/">
    <div class="nav-box-header"><span class="nav-box-num">5.14</span><span class="nav-box-title">Workshop Submission</span></div>
    <p class="nav-box-desc">FCAJ Portal submission values, group summary .md, and editable architecture .xml.</p>
  </a>
</div>

## Overall architecture diagram

![AUREL architecture diagram in the AWS Singapore Region](/images/5-Workshop/aurel-architecture.jpg)

## Attached resources and files

| Category | Downloadable files | Description |
| --- | --- | --- |
| SAM / CloudFormation | [template.yaml](/files/5-Workshop/cloudformation/template.yaml) · [artifacts.yaml](/files/5-Workshop/cloudformation/artifacts.yaml) · [amplify.yaml](/files/5-Workshop/cloudformation/amplify.yaml) · [amplify-codecommit.yaml](/files/5-Workshop/cloudformation/amplify-codecommit.yaml) · [observability.json](/files/5-Workshop/cloudformation/observability.json) | IaC templates for backend, artifacts, Amplify, and CloudWatch |
| Architecture | [AUREL-Architecture.xml](/files/5-Workshop/architecture/AUREL-Architecture.xml) · [AUREL-Architecture.drawio](/files/5-Workshop/architecture/AUREL-Architecture.drawio) · [AUREL-Monitoring.drawio](/files/5-Workshop/architecture/AUREL-Monitoring.drawio) | Editable architecture XML for submission and draw.io source diagrams |
| Scripts | [bootstrap-admin.py](/files/5-Workshop/scripts/bootstrap-admin.py) · [configure-api-logs.py](/files/5-Workshop/scripts/configure-api-logs.py) · [create-calculator-estimate.py](/files/5-Workshop/scripts/create-calculator-estimate.py) | Helper scripts for Cognito admin creation, API logs, and Calculator estimate |
| Cost and submission | [aurel-cost-estimate.csv](/files/5-Workshop/cost/aurel-cost-estimate.csv) · [aws-calculator-results.csv](/files/5-Workshop/cost/aws-calculator-results.csv) · [AUREL-Project-Summary.md](/files/5-Workshop/submission/AUREL-Project-Summary.md) | Cost breakdown CSV, Pricing Calculator results, and group summary `.md` |
