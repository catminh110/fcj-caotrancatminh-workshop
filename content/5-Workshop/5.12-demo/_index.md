---

title: "Demo and evidence"
date: 2026-01-01
weight: 12
chapter: false
pre: " <b> 5.12. </b> "

---

## Live production application

- Public restaurant website: [https://main.d2rkhtb7c0k5r7.amplifyapp.com](https://main.d2rkhtb7c0k5r7.amplifyapp.com)
- Staff admin dashboard: [https://main.d2rkhtb7c0k5r7.amplifyapp.com/admin](https://main.d2rkhtb7c0k5r7.amplifyapp.com/admin)
- Application source repository: [github.com/ndthuy21/aurel-restaurant](https://github.com/ndthuy21/aurel-restaurant)

> Administrator passwords are never published in reports. Menu names, pricing, and venue addresses are sample demo data; never submit real personal customer information against the live demo.

## FantasticFive group demo video

<iframe src="https://www.youtube.com/embed/_Dpp0RJAG_w" title="FantasticFive AWS Project - AUREL demo" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" style="display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:4px"></iframe>

YouTube link: [FantasticFive AWS Project Demo (4m 21s)](https://youtu.be/_Dpp0RJAG_w), demonstrating guest browsing, reservation/contact forms, and the AUREL admin menu interface.

## Presentation script (8 to 11 minutes)

| Duration | Section | Key message and evidence |
| --- | --- | --- |
| `1 min` | Problem statement and architecture diagram | Guest/admin boundaries and serverless trade-offs |
| `1 min` | Menu page: search `"pho"`, filter, paginate | `100` dishes served live from API Gateway/DynamoDB |
| `1 min` | Reservation form and invalid payload test | Server-side Zod validation beyond client checks |
| `2 min` | Lab booking and `/admin` sign-in | UUID idempotency, `pending` workflow, durable persistence |
| `1 min` | Menu edit and private S3 image upload | File validation, S3 storage, and presigned GET URLs |
| `1 min` | Amazon CloudWatch walkthrough | Request counts, `4xx`/`5xx`, structured logs, and 4 alarms |
| `1 min` | COST and Resource Cleanup | Workload model, AWS Pricing Calculator, `Retain` cleanup |
| `1 to 3 min` | Technical Q&A | SES sandbox, MFA roadmap, Lambda quota, DynamoDB transactions |

## Live screenshot and verification evidence

![AUREL homepage running live on AWS Amplify](/images/5-Workshop/demo-homepage.png)

- [Deployment and commit summary (`deployment-summary.json`)](/files/5-Workshop/evidence/deployment-summary.json)
- [15 live HTTP checks (`live-http-checks.json`)](/files/5-Workshop/evidence/live-http-checks.json)
- [14 AWS backend checks (`backend-checks.json`)](/files/5-Workshop/evidence/backend-checks.json)
- [100-dish menu checks (`menu-checks.json`)](/files/5-Workshop/evidence/menu-checks.json)
- [Gallery checks (`gallery-checks.json`)](/files/5-Workshop/evidence/gallery-checks.json)
- [CloudWatch monitoring evidence (`monitoring.json`)](/files/5-Workshop/evidence/monitoring.json)
- [YouTube demo verification (`youtube-demo-check.json`)](/files/5-Workshop/evidence/youtube-demo-check.json)
