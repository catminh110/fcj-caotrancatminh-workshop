---
title: "Blog 1"
date: 2026-11-10
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
---

# Amazon EC2: Eliminating Hardcoded Access Keys and Securing Workloads with IAM Instance Profiles

| Field | Information |
| --- | --- |
| **Title** | Amazon EC2: Eliminating Hardcoded Access Keys and Securing Workloads with IAM Instance Profiles |
| **Author** | Cao Trần Cát Minh |
| **Published Date** | 10/11/2026 |
| **Community** | [AWS Study Group VN](https://www.facebook.com/groups/awsstudygroupfcj) |
| **Tags** | `#AWS` `#AWSStudyGroup` `#FCAJ` `#CloudSecurity` `#IAM` `#EC2` `#InstanceProfile` `#IMDSv2` |

One of the most common security risks when deploying applications onto Amazon EC2 for the first time is creating an IAM User, generating static Access Keys, and configuring them directly on the server or injecting them into environment variables.

So how can applications running on EC2 call other AWS services securely without storing any static credentials on disk?

## 1. Risks of Using Static Access Keys on EC2

When an application on EC2 needs to interact with Amazon S3 or Amazon CloudWatch, running `aws configure` or saving an Access Key ID and Secret Access Key in configuration files creates **long-term credentials**.

- Static keys **never expire automatically**. If the instance is compromised or source code is accidentally pushed to a public repository such as GitHub or GitLab, attackers can gain full access to your AWS resources.
- As the system scales to dozens of instances, manually revoking, updating, and rotating keys periodically—or whenever team members change—creates heavy operational overhead and increases the chance of outages or leaks.

For these reasons, AWS recommends eliminating static keys on EC2 completely and replacing them with **IAM Instance Profiles**.

## 2. How IAM Roles and Instance Profiles Work

An **IAM Instance Profile** acts as a container that attaches an **IAM Role** directly to an EC2 instance at launch time or while the instance is already running.

Instead of static keys, this mechanism combines **AWS Security Token Service (AWS STS)** and the **Instance Metadata Service (IMDSv2)**:

- When an application or the AWS CLI/SDK on EC2 makes an API call, it automatically queries the link-local endpoint `169.254.169.254` over IMDSv2 to retrieve temporary credentials.
- These credentials consist of a temporary **Access Key ID**, **Secret Access Key**, and a short-lived **Session Token**.
- Before the token expires, the instance automatically requests fresh credentials from AWS STS and rotates them seamlessly in the background without restarting the application or changing source code.

## 3. Enforcing the Principle of Least Privilege

Beyond automatic credential rotation, IAM Roles tightly scope what each server is allowed to do via attached IAM Policies.

Rather than granting broad administrative privileges, you define only the exact permissions the EC2 workload requires—such as writing objects to one specific S3 Bucket or pushing logs to a designated CloudWatch Log Group.

**Core security benefits:**
- Zero long-term credentials stored on EC2 disks.
- Automatic issuance and background rotation of temporary tokens via AWS STS and IMDSv2.
- Centralized access governance: updating an IAM Role's policy takes effect across every EC2 instance attached to that role immediately.

## 4. Implementation and Verification Steps

Standard setup in the AWS Management Console takes 3 straightforward steps:

1. **Create an IAM Role:** Open the IAM Console and choose **Create role** with Trusted entity set to **AWS service** and Use case set to **EC2**. Attach the minimum required application policies (such as scoped S3 permissions) along with `AmazonSSMManagedInstanceCore` if you want to manage instances via **AWS Systems Manager Session Manager** without opening port 22 (SSH).
2. **Attach the Role to EC2:** In the EC2 Console, select the target instance, open **Actions → Security → Modify IAM role**, choose the newly created role, and save.
3. **Verify on the Instance:** Connect to the EC2 instance and run `aws sts get-caller-identity`. If the command returns the ARN of your attached IAM Role without running `aws configure`, the workload is ready to operate securely.

```bash
# Verify the IAM Role identity attached to the EC2 instance (without aws configure)
aws sts get-caller-identity

# Retrieve an IMDSv2 session token and inspect the attached IAM Role credentials metadata
TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")
curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/iam/security-credentials/
```

## 5. Post Screenshot & Flow Diagram

![Blog 1 - AWS EC2 Instance Profile](/images/3-BlogsPosted/blog1-ec2-instance-profile.jpg)

## Conclusion

Migrating from static Access Keys to **IAM Instance Profiles** is a foundational, mandatory step to secure compute workloads on AWS. It eliminates the risk of leaked long-term credentials in code or config files while automating server identity management according to AWS security best practices.

## References & Hands-on Lab
- [AWS IAM User Guide — Using an IAM role to grant permissions to applications running on Amazon EC2 instances](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html)
- [Amazon EC2 User Guide — Configure the Instance Metadata Service (IMDSv2)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html)
- [FCAJ Lab 000048 — IAM Instance Profile & EC2 Security](https://000048.awsfcaj.com/)
