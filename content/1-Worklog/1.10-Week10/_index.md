---

title: "Week 10 Worklog"
date: 2026-01-01
weight: 10
chapter: false
pre: " <b> 1.10. </b> "

---

## 1. Weekly objectives
- Deliver private **Amazon S3** dish photo uploads via Presigned URLs and visual menu editing in Admin.
- Finalize technical documentation (`docs/guide.md`, `README.md`), run Vitest automated suites, and initialize the Hugo internship report site.

## 2. Daily tasks

| Day | Task Implemented | Start Date (DD/MM/YYYY) | Completion Date (DD/MM/YYYY) | Reference Material |
| --- | --- | --- | --- | --- |
| Monday | - Build dish image uploads directly to private S3 via Presigned URLs<br>- Complete visual Add/Edit dish workflow in Admin (`Add photo uploads and visual menu editing`) | 16/11/2026 | 16/11/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |
| Tuesday | - Attend the AWS office and check in on time<br>- Finalize `docs/guide.md` and the AWS architecture diagram in `README.md`<br>- Set up the Hugo internship report website (`fcj-caotrancatminh-workshop`) | 17/11/2026 | 17/11/2026 | [Workshop Portfolio Repo](https://github.com/catminh110/fcj-caotrancatminh-workshop) |
| Wednesday | Add an alternate deployment path via AWS CodeCommit (`infra/artifacts.yaml`, `infra/amplify-codecommit.yaml`) without requiring a GitHub token | 18/11/2026 | 18/11/2026 | [AWS CodeCommit User Guide](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) |
| Thursday | Write and execute **Vitest** unit/integration suites (`tests/`) covering auth, reservation capacity checks, and DynamoDB mocks | 19/11/2026 | 19/11/2026 | [DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) |
| Friday | - Run `pnpm check` and `pnpm test:smoke` to verify production-mode behavior locally<br>- Saturday (`21/11/2026`): Attend **AWS Student Community Day Vietnam 2026** at the AWS office (Bitexco 26th Floor), join **Quiz Quest** / **Word Quest** minigames and receive a prize on stage | 20/11/2026 | 21/11/2026 | [Vitest Documentation](https://vitest.dev/guide/) |

## 3. Weekly outcomes
- Delivered private S3 dish photo management via Presigned URLs and intuitive menu editing in Admin.
- Completed `docs/guide.md`, the CodeCommit deployment option, and initialized the Hugo report site.
- Passed TypeScript type-checking, Vitest unit/integration suites, and local production smoke tests (`pnpm check`, `pnpm test:smoke`).
