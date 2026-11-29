---

title: "COST: Estimate and optimisation"
date: 2026-01-01
weight: 10
chapter: false
pre: " <b> 5.10. </b> "

---

## Workload scenario and methodology

Estimates are modeled for Asia Pacific (Singapore, `ap-southeast-1`) in USD/month before VAT, AWS Credits, Free Tier offsets, or savings discounts.

Monthly assumptions cover `10,000` site visits, `100,000` API requests, `100,000` SSR requests (`200 ms`, `0.5 GB`), `20 GB` frontend transfer, `100,000` Lambda invocations (`200 ms`, `0.25 GB` = `5,000 GB-seconds`), `5` Cognito admins, `1,000` SES emails, a `0.1 GB` DynamoDB table (`3.2M` RRUs buffering strong-consistency reads for 100-item `GET /menu`; `20,000` WRUs including limiter and transactions), `2 GB` S3, `0.25 GB` log ingestion, `4` alarms, and `1` dashboard.

## Detailed operating cost breakdown (26 lines)

| Service / Item | Quantity | Unit rate (USD) | Monthly cost (USD) |
| --- | --- | --- | ---: |
| Amplify build | `30` minutes | `0.01` | `$0.3000` |
| Amplify storage | `1` GB-month | `0.023` | `$0.0230` |
| Amplify transfer | `20` GB | `0.15` | `$3.0000` |
| Amplify SSR requests | `100,000` requests | `0.0000003` | `$0.0300` |
| Amplify SSR duration | `2.778` GB-hours | `0.20` | `$0.5556` |
| Lambda arm64 compute | `5,000` GB-seconds | `0.0000133334` | `$0.0667` |
| Lambda requests | `100,000` requests | `0.0000002` | `$0.0200` |
| HTTP API requests | `100,000` requests | `0.00000125` | `$0.1250` |
| DynamoDB strong reads | `3,200,000` RRU | `0.0000001425` | `$0.4560` |
| DynamoDB writes | `20,000` WRU | `0.00000071` | `$0.0142` |
| DynamoDB storage | `0.1` GB-month | `0.285` | `$0.0285` |
| DynamoDB PITR | `0.1` GB-month | `0.228` | `$0.0228` |
| S3 Standard storage | `2` GB-month | `0.025` | `$0.0500` |
| S3 PUT | `1,000` requests | `0.000005` | `$0.0050` |
| S3 GET | `10,000` requests | `0.0000004` | `$0.0040` |
| Cognito Essentials | `5` MAU | `0.015` | `$0.0750` |
| SES Essentials outbound | `1,000` emails | `0.00016` | `$0.1600` |
| CloudWatch logs ingestion | `0.25` GB | `0.70` | `$0.1750` |
| CloudWatch log storage | `0.1` GB-month | `0.03` | `$0.0030` |
| CloudWatch standard alarms | `4` alarm-months | `0.10` | `$0.4000` |
| CloudWatch dashboard (allowance) | `1` dashboard-month | `3.00` | `$3.0000` |
| Report Amplify transfer | `1` GB | `0.15` | `$0.1500` |
| Report Amplify storage | `0.1` GB-month | `0.023` | `$0.0023` |
| API/S3 internet transfer allowance | `1` budget allowance | `2.00` | `$2.0000` |
| CodeCommit allowance | `1` budget allowance | `1.00` | `$1.0000` |
| Report build & SSR allowance | `1` budget allowance | `0.50` | `$0.5000` |
| Total operating budget | | | `$12.17` |
| Budget with +25% contingency | | | `$15.21` |

Attached files: [aurel-cost-estimate.csv](/files/5-Workshop/cost/aurel-cost-estimate.csv) · [aurel-cost-assumptions.json](/files/5-Workshop/cost/aurel-cost-assumptions.json).

## AWS Pricing Calculator API result

Workload estimate `AUREL-FCAJ-20261103` was created with the AWS Pricing Calculator API (`CreateWorkloadEstimate`, `VALID` across all 20 usage lines, `BEFORE_DISCOUNTS`, pricing timestamp `03/11/2026`, Estimate ID: `5c91cb04-0f41-436d-ae5f-72733aa95e31`).

| AWS service | AWS calculated cost (USD/month) |
| --- | ---: |
| `AWSAmplify` | `$4.419412` |
| `AmazonCloudWatch` | `$0.578000` |
| `AmazonDynamoDB` | `$0.493000` |
| `AmazonSES` | `$0.160000` |
| `AmazonApiGateway` | `$0.125000` |
| `AWSLambda` | `$0.086667` |
| `AmazonCognito` | `$0.075000` |
| `AmazonS3` | `$0.059000` |
| Total (20 modelled lines) | `$5.996079` |

The difference between `$6.00` and `$12.17` comes from allowances outside the 20 Calculator lines: `$3.00` for the CloudWatch dashboard, `$2.00` for API/S3 internet transfer, `$1.00` for CodeCommit, plus storage and rounding buffers.

API outputs and reproduction script: [aws-calculator-estimate.json](/files/5-Workshop/cost/aws-calculator-estimate.json) · [aws-calculator-usage.json](/files/5-Workshop/cost/aws-calculator-usage.json) · [aws-calculator-results.csv](/files/5-Workshop/cost/aws-calculator-results.csv) · [create-calculator-estimate.py](/files/5-Workshop/scripts/create-calculator-estimate.py) · [aws-calculator-inputs.json](/files/5-Workshop/cost/aws-calculator-inputs.json).

```bash
# Inspect the saved estimate in the owning AWS account
aws bcm-pricing-calculator get-workload-estimate \
  --region us-east-1 --identifier 5c91cb04-0f41-436d-ae5f-72733aa95e31
aws bcm-pricing-calculator list-workload-estimate-usage \
  --region us-east-1 --workload-estimate-id 5c91cb04-0f41-436d-ae5f-72733aa95e31
```

This estimate was created and exported through the AWS Cost Management Console API without a public `calculator.aws` share link or Console-exported PDF, so all raw JSON/CSV results and the reproduction script are attached above.

## Cost optimization and control strategies

1. Lambda, HTTP API, and DynamoDB `PAY_PER_REQUEST` incur near-zero idle spend and avoid 24/7 EC2, RDS, or NAT Gateway charges.
2. WebP dish photos and self-hosted WOFF2 fonts keep Amplify transfer bytes low.
3. A 30-day S3 lifecycle rule expires `uploads/` demo objects and 14-day CloudWatch log retention caps log storage growth.
4. Hosting portfolio documentation in a separate Hugo repository stops report edits from triggering paid Amplify SSR builds.
5. Enable AWS Budgets alerts and run the manual `Retain` cleanup checklist in [Section 5.11](../5.11-cleanup/) when finishing the lab.

## References
- [AWS Pricing Calculator Documentation](https://docs.aws.amazon.com/cost-management/latest/userguide/pricing-calculator.html)
- [AWS Amplify Pricing](https://aws.amazon.com/amplify/pricing/)
- [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/)
- [Amazon SES Pricing](https://aws.amazon.com/ses/pricing/)
