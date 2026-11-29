---

title: "Troubleshooting and technical lessons"
date: 2026-01-01
weight: 13
chapter: false
pre: " <b> 5.13. </b> "

---

## Technical issues encountered and resolved

| Issue | Root cause analysis | Resolution and evidence |
| --- | --- | --- |
| Windows font glyph rendering | System-dependent fonts and symbols risked missing Vietnamese diacritics | Self-hosted Noto Sans / Noto Serif via `next/font/local`, checked NFC/NFD, replaced symbol characters with SVG |
| Nested root folder in ZIP archive | Amplify build failed when `package.json` was not at archive root | Built `scripts/package-source.py` to produce clean root-level archives |
| Reserved Concurrency `10` vs Quota `10` | AWS requires unreserved concurrency headroom in the account | Removed `ReservedConcurrentExecutions`, kept API Gateway throttling, documented quota |
| CORS / BFF origin mismatches | Public browser requests and Next.js BFF calls enforce distinct origin checks | Synchronized `FrontendOrigin` across API Gateway, S3 CORS, `APP_ORIGIN`, and SSR env rebuilds |
| SES Sandbox boundaries | Successful test sends do not cover arbitrary unverified guest emails | Verified sender, tested mailbox simulator, persisted reservations before SES calls, documented limits |
| Docs commits triggering app builds | Branch-based Amplify CI builds on every push | Cancelled docs-only builds and hosted portfolio documentation in a separate repository |
| Legacy 8-dish to 100-dish migration | Needed to add sample items without overwriting admin-edited records | Created backup and made `seed-aws.mjs` idempotent for existing items |
| Multi-location reference venue imagery | Risk of misrepresenting a real commercial restaurant | Documented reference/inspiration attributions clearly in `SPACE-PHOTO-CREDITS.md` |

## Technical lessons learned

Tracing requests along the data path (`Browser > BFF > API Gateway > Lambda > DynamoDB/S3/SES`) isolates auth, CORS, and validation failures quickly. Passing builds or HTTP `200` do not prove transactional integrity, least-privilege IAM, or accessibility, just as an SES delivery failure does not roll back a committed DynamoDB reservation.

Least privilege requires checking individual IAM actions and resource ARNs instead of relying on broad policy names. `DeletionPolicy: Retain` protects persistent stores from accidental stack deletion, but operators still have to track and manually clean up retained buckets and tables at the end of a lab.

## Next priorities

1. Move deployments off root to IAM Identity Center or temporary roles, narrow DynamoDB IAM actions, and add TOTP MFA challenge UI.
2. Attach SNS email subscriptions to CloudWatch Alarms and configure AWS Budgets alerts.
3. Add an Outbox, DynamoDB Streams, SQS, and DLQ pipeline for asynchronous email retries.
4. Add server-side pagination to `/admin/*` APIs, expiration rules for stale `pending` reservations, and physical table/duration modeling.
5. Run controlled load tests (`5 req/s` `p95` verification), a DynamoDB PITR restore drill, and cross-device Windows and mobile accessibility checks.
