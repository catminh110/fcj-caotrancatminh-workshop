# AUREL: Serverless Restaurant Platform

Team: FantasticFive (Cao Trần Cát Minh & teammates)

Programme: FCAJ - FPT - Season 4

Submission deadline: 30 November 2026, 23:59, Vietnam time

AWS Region: Asia Pacific (Singapore), ap-southeast-1

## Problem statement

A small restaurant needs a consistent way to present its menu, collect reservation requests and maintain dish information. Requests arriving through several channels are difficult to track. Repeated submissions can create duplicate reservations, while uncoordinated updates can exceed a time slot's capacity.

AUREL provides a customer website and an authenticated staff dashboard. Its scope includes restaurant information, a sample menu of 100 Vietnamese dishes, a gallery, contact messages, reservation requests and dish photo uploads. Staff review and confirm reservation requests. The sample uses a capacity of 24 guests per time slot.

## Proposed Solution

The application uses Next.js, TypeScript and Tailwind CSS on AWS Amplify Hosting. Amazon API Gateway HTTP API invokes an AWS Lambda backend. Amazon DynamoDB stores menu items, reservations, contacts, capacity counters and rate-limit records. Amazon Cognito authenticates administrators. Lambda stores uploaded photos in a private Amazon S3 bucket and uses Amazon SES for reservation receipt emails. Amazon CloudWatch collects logs and metrics.

Public menu, reservation and contact requests go from the browser to API Gateway. Administrator requests pass through a Next.js backend-for-frontend (BFF). The BFF stores the Cognito access token in an HttpOnly cookie and forwards it to the API. API Gateway validates the JWT, and Lambda checks the access-token type and administrator group. Runtime access to AWS resources is granted by the Lambda IAM execution role.

DynamoDB on-demand capacity and Lambda suit a small application with variable demand. A transaction saves each reservation and updates its capacity counter together. Private S3 storage supports image uploads without public bucket access. The implementation uses regional managed services and their service endpoints.

## End to end workflow

1. **Browse.** A guest loads the Next.js website from Amplify over HTTPS. The browser calls the public menu API. Lambda queries DynamoDB and returns dishes that are available.
2. **Submit a reservation.** The guest chooses a date, time and party size. The backend validates the request, consent, submission limits and booking window.
3. **Save consistently.** DynamoDB conditionally creates the reservation and increments the selected slot's guest count in one transaction. Replaying a stored request UUID returns its existing identifier. The slot capacity is enforced by conditional updates.
4. **Send a receipt.** After a successful save, Lambda attempts to send a receipt through SES. Staff can review the saved request even if email delivery fails. The deployed SES identity is subject to sandbox recipient restrictions.
5. **Manage requests.** Staff authenticate with Cognito through the BFF. Authorised staff can review requests, update reservation status, manage the menu and read contact messages.
6. **Upload a photo.** Staff select a JPEG, PNG or WebP image up to 2 MB. The authenticated request reaches Lambda, which validates the file and writes it under the private S3 `menu-images/` prefix. DynamoDB records its association with the dish.
7. **Display the photo.** A request for a dish image is checked against the dish's current image version and visibility. The application returns a temporary S3 GET URL for an authorised image.
8. **Operate and deploy.** CodeCommit pushes trigger Amplify builds for the website and BFF. Backend updates use AWS CLI and SAM/CloudFormation with an S3 artifacts bucket. CloudWatch provides API access logs, Lambda logs, a dashboard and four alarms. The current alarms have no external notification target.

## Additional (Optioned)

The report includes bilingual setup, deployment, validation, security, cost and cleanup instructions. It also includes three technical blog records and event participation records.

Recorded validation includes TypeScript checks, 30 automated tests, Lambda and Next.js builds, and 41 local HTTP smoke assertions. The report distinguishes mocked DynamoDB tests from AWS checks. Read-only AWS checks confirmed the backend and observability stacks and inspected the four alarms. Separate lab load testing, a table restore exercise and Windows/mobile testing remain follow-up activities. The [FantasticFive group demo](https://youtu.be/_Dpp0RJAG_w) demonstrates the guest pages, reservation/contact forms and the admin interface.

Future improvements include an outbox and SQS worker for email retries, MFA challenge handling, narrower DynamoDB action permissions and paginated administration APIs. The cleanup guide addresses retained S3 buckets and DynamoDB tables.

## Cost

The workload assumptions are 10,000 visits per month, 100,000 API requests, 100,000 SSR requests, 20 GB of frontend delivery, five administrators, 1,000 emails and modest database, object and log storage. The AWS Pricing Calculator workload also includes a small allowance for hosting the report. These are planning assumptions.

The saved AWS Pricing Calculator estimate contains 20 valid usage lines for eight services. It was created on 3 November 2026 with Singapore usage types and USD pricing.

| Service | Estimated USD/month |
| --- | ---: |
| AWS Amplify | 4.419412 |
| AWS Lambda | 0.086667 |
| Amazon API Gateway | 0.125000 |
| Amazon CloudWatch | 0.578000 |
| Amazon Cognito | 0.075000 |
| Amazon DynamoDB | 0.493000 |
| Amazon S3 | 0.059000 |
| Amazon SES | 0.160000 |
| Total for the 20 modelled usage lines | 5.996079 |

The operating budget is USD 12.17/month, with a 25% contingency budget of USD 15.21/month. The difference covers the dashboard, additional transfer, CodeCommit and rounding allowances described in report section 5.10. VAT, credits, support plans and services outside the model require separate assessment. Actual charges depend on usage.

Cost controls include on-demand capacity, scoped service access, lifecycle expiry for demonstration uploads, defined log retention and resource cleanup after the lab.

[Live application](https://main.d2rkhtb7c0k5r7.amplifyapp.com/) · [Bilingual report](https://catminh110.github.io/fcj-caotrancatminh-workshop/vi/) · [Application source](https://github.com/ndthuy21/aurel-restaurant) · [Cost evidence](https://catminh110.github.io/fcj-caotrancatminh-workshop/vi/5-workshop/5.10-cost/) · [Architecture XML](https://catminh110.github.io/fcj-caotrancatminh-workshop/files/5-Workshop/architecture/AUREL-Architecture.xml)
