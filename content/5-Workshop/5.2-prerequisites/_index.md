---

title: "Prerequisites"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2. </b> "

---

## AWS account and permissions

You need an AWS account with permission to deploy CloudFormation stacks and manage `DynamoDB`, `S3`, `Lambda`, `API Gateway`, `Cognito`, `SES`, `Amplify`, `CodeCommit`, `CloudWatch`, and `IAM` resources. Use AWS IAM Identity Center (SSO) or temporary IAM roles, and avoid creating static root access keys.

You also need an email address you own to verify the Amazon SES identity and create the lab administrator account. Always deploy into an isolated lab account rather than the shared public demo.

## Required tools

| Tool | Version / Purpose |
| --- | --- |
| Node.js | `22.13+` (Node 22 LTS recommended) |
| pnpm | `11.25.0` per `packageManager` |
| AWS CLI | `v2`, configured with SSO or temporary credentials |
| Python | `3.9+` for packaging scripts and admin bootstrap |
| Git | Pushing to AWS CodeCommit or GitHub |
| SAM CLI | Optional (`sam validate` / `sam build`); main guide uses `aws cloudformation package/deploy` |
| Hugo | `0.134.3` (extended) for building this portfolio site locally |

Docker is not required because Lambda bundling runs through `esbuild`.

```bash
node --version
pnpm --version
aws --version
python3 --version
git --version

aws configure sso --profile aurel-lab
aws sso login --profile aurel-lab
export AWS_PROFILE=aurel-lab
export AWS_REGION=ap-southeast-1
aws sts get-caller-identity
```

> Mask AWS Account IDs in screenshots or reports, and never commit Access Keys, Session Tokens, or passwords to Git.

## Quotas and budget checks

New or sandbox AWS accounts often carry a Lambda concurrency quota of 10. Do not set `ReservedConcurrentExecutions` to 10 because AWS requires unreserved concurrency headroom. Default API Gateway throttling (`10 req/s`, burst `20`) smooths bursts without guaranteeing zero Lambda throttling. Review Service Quotas and configure AWS Budgets aligned with [Section 5.10: COST](../5.10-cost/) before running the lab.

## References
- [AWS IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [Configure AWS IAM Identity Center (SSO) with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html)
