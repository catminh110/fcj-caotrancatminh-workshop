---
title: "Amazon EC2: Eliminating hardcoded Access Keys and securing workloads with IAM Instance Profiles"
menuTitle: "Blog 1"
date: 2026-11-10
weight: 1
chapter: false
pre: " <b> 3.1. </b> "
---

| Field | Information |
| --- | --- |
| Title | Amazon EC2: Eliminating hardcoded Access Keys and securing workloads with IAM Instance Profiles |
| Author | Cao Trần Cát Minh |
| Published date | 10/11/2026 |
| Community | [AWS Study Group VN: Original Post](https://www.facebook.com/groups/awsstudygroupfcj/posts/2332479147517044) |
| Tags | `#AWS` `#AWSStudyGroup` `#FCAJ` `#CloudSecurity` `#IAM` `#EC2` `#InstanceProfile` `#IMDSv2` |

When deploying onto Amazon EC2 for the first time, teams often create an IAM User, generate static Access Keys, and store them directly on the server or inside environment variables. Replacing those keys with an IAM Instance Profile keeps static credentials off the disk altogether.

## 1. Risks of static Access Keys on EC2

Running `aws configure` or saving an Access Key ID and Secret Access Key in configuration files leaves long-term credentials on the EC2 instance.

Static keys do not expire automatically. If the instance is compromised or code is accidentally pushed to a public GitHub or GitLab repository, anyone holding those keys can access resources in the AWS account. As fleet size grows across dozens of instances, manually revoking and rotating keys periodically or during team turnover creates unnecessary operational risk.

## 2. How IAM Roles and Instance Profiles work

An IAM Instance Profile is a container that attaches an IAM Role directly to an EC2 instance at launch or while it is running.

This setup relies on AWS Security Token Service (AWS STS) and the Instance Metadata Service (IMDSv2). When an application or the AWS CLI/SDK on EC2 calls an AWS API, the SDK queries the link-local endpoint `169.254.169.254` over IMDSv2 and receives short-lived credentials containing a temporary Access Key ID, Secret Access Key, and Session Token. Before a token expires, the instance requests fresh credentials from AWS STS in the background without restarting the application or changing source code.

## 3. Enforcing least privilege

IAM Roles also limit what each server can access through attached IAM Policies. Instead of broad administrative permissions, grant only the exact actions the workload needs, such as writing objects to one S3 Bucket or sending logs to one CloudWatch Log Group. Updating the role's policy applies across every attached EC2 instance at once without logging into individual hosts.

## 4. Implementation and verification steps

Setting this up in the AWS Management Console takes three steps:

1. Open the IAM Console and choose Create role with Trusted entity set to AWS service and Use case set to EC2. Attach the minimum required application policies (such as scoped S3 permissions), plus `AmazonSSMManagedInstanceCore` if you want to connect through AWS Systems Manager Session Manager without opening port 22 (SSH).
2. In the EC2 Console, select the target instance, open `Actions > Security > Modify IAM role`, pick the new role, and save.
3. Connect to the instance and run `aws sts get-caller-identity`. Seeing the attached IAM Role ARN without ever running `aws configure` confirms the setup works.

```bash
# Verify the IAM Role identity attached to the EC2 instance (without aws configure)
aws sts get-caller-identity

# Retrieve an IMDSv2 session token and inspect the attached IAM Role credentials metadata
TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")
curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/iam/security-credentials/
```

## 5. Screenshot and flow diagram

![Blog 1 - AWS EC2 Instance Profile](/images/3-BlogsPosted/blog1-ec2-instance-profile.jpg)

## References and hands-on lab
- [AWS IAM User Guide: Using an IAM role to grant permissions to applications running on Amazon EC2 instances](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html)
- [Amazon EC2 User Guide: Configure the Instance Metadata Service (IMDSv2)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html)
- [FCAJ Lab 000048: IAM Instance Profile & EC2 Security](https://000048.awsfcaj.com/)
