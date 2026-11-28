---
title: "Workshop"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5. </b> "
---

# AWS Cloud Workshop

## Workshop Information

| Item | Details |
| --- | --- |
| **Workshop Title** | `[TODO: AWS Workshop Title]` |
| **Author** | Cao Trần Cát Minh |
| **Target AWS Region** | `[TODO: e.g., ap-southeast-1 / us-east-1]` |
| **Core AWS Services** | `[TODO: List main AWS services used]` |
| **Attachments Path** | `static/files/5-Workshop/` |

## Workshop Modules

<div class="box-grid">
  <a class="nav-box" href="5.1-workshop-overview/">
    <div class="nav-box-header"><span class="nav-box-num">5.1</span><span class="nav-box-title">Overview &amp; Architecture</span></div>
    <p class="nav-box-desc">Problem scenario, overall AWS architecture diagram, and core component breakdown.</p>
  </a>
  <a class="nav-box" href="5.2-prerequiste/">
    <div class="nav-box-header"><span class="nav-box-num">5.2</span><span class="nav-box-title">Prerequisites</span></div>
    <p class="nav-box-desc">AWS account, IAM permissions, local CLI/IaC tools, and environment bootstrap.</p>
  </a>
  <a class="nav-box" href="5.3-module-1/">
    <div class="nav-box-header"><span class="nav-box-num">5.3</span><span class="nav-box-title">Module 1: Core Infrastructure</span></div>
    <p class="nav-box-desc">VPC networking, subnets, security groups, IAM roles, and foundational storage.</p>
  </a>
  <a class="nav-box" href="5.4-module-2/">
    <div class="nav-box-header"><span class="nav-box-num">5.4</span><span class="nav-box-title">Module 2: Service Deployment</span></div>
    <p class="nav-box-desc">Compute, containers or serverless services, database setup, and application deployment.</p>
  </a>
  <a class="nav-box" href="5.5-module-3/">
    <div class="nav-box-header"><span class="nav-box-num">5.5</span><span class="nav-box-title">Module 3: Testing &amp; Security</span></div>
    <p class="nav-box-desc">End-to-end validation, CloudWatch monitoring, logging, alarms, and security hardening.</p>
  </a>
  <a class="nav-box" href="5.6-cleanup/">
    <div class="nav-box-header"><span class="nav-box-num">5.6</span><span class="nav-box-title">Clean Up Resources</span></div>
    <p class="nav-box-desc">Ordered teardown steps and scripts to remove all provisioned AWS resources.</p>
  </a>
</div>

## Learning Objectives & Architecture

### Learning Objectives
- `[TODO: Objective 1]`
- `[TODO: Objective 2]`
- `[TODO: Objective 3]`

### Overall Architecture Diagram
- **Expected diagram path:** `/images/5-Workshop/5.1-Workshop-overview/overall-architecture.png`

<!-- Uncomment and update filename when the architecture diagram is ready:
![Overall AWS Architecture Diagram](/images/5-Workshop/5.1-Workshop-overview/overall-architecture.png)
-->

## Shared Workshop Attachments

| Category | Directory Path | Description |
| --- | --- | --- |
| **CloudFormation** | `static/files/5-Workshop/cloudformation/` | Infrastructure templates (`.yaml`, `.yml`, `.json`) |
| **Terraform** | `static/files/5-Workshop/terraform/` | Terraform configurations and `.tfvars` files |
| **Docker** | `static/files/5-Workshop/docker/` | `Dockerfile` and `docker-compose.yml` manifests |
| **Scripts** | `static/files/5-Workshop/scripts/` | Deployment, verification, and cleanup scripts |
