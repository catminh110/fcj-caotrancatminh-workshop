---

title: "Testing and validation"
date: 2026-01-01
weight: 8
chapter: false
pre: " <b> 5.8. </b> "

---

## Recorded verification results

The AUREL homepage returns HTTP `200`, the public `/menu` endpoint returns 100 unique dishes, and unauthenticated `/admin/*` requests return HTTP `401`.

| Test group | Recorded result | Scope and notes |
| --- | --- | --- |
| Local (`pnpm check` and smoke) | 30 Vitest tests pass; Lambda and Next.js build; 41 local HTTP smoke assertions | Verified at commit `0d4542a`; DynamoDB transactions use mocks locally |
| AWS Backend | 14/14 checks passed | Cognito access token auth, ID token rejection, reservation persistence/status/UUID idempotency, real S3 PUT/GET, contact inquiry |
| Menu release | Public and Admin APIs return 100 dishes, 100 byte-verified images, 7 pages HTTP `200` | HTTP, asset, and auth checks |
| Gallery release | 12 gallery cards, 8 venue photos, 20 byte-verified assets, menu intact at 100 | HTTP and SSR HTML checks |
| Vietnamese fonts | 6 WOFF2 font files; NFC/NFD Vietnamese glyph checks | Bundled via `next/font/local` |
| Monitoring | `aurel-observability` stack verified with 4 alarms | Details in [Section 5.9](../5.9-operations/) |

JSON evidence files: [backend-checks.json](/files/5-Workshop/evidence/backend-checks.json) · [menu-checks.json](/files/5-Workshop/evidence/menu-checks.json) · [gallery-checks.json](/files/5-Workshop/evidence/gallery-checks.json) · [live-http-checks.json](/files/5-Workshop/evidence/live-http-checks.json) · [deployment-summary.json](/files/5-Workshop/evidence/deployment-summary.json).

## Reproducible negative requests

```bash
export API_URL=YOUR_API_URL
curl -i "$API_URL/admin/reservations"
curl -i -X POST "$API_URL/reservations" \
  -H 'Content-Type: application/json' --data '{}'
curl -i -X POST "$API_URL/reservations" \
  -H 'Content-Type: application/json' --data '{bad-json'
curl -i -X OPTIONS "$API_URL/menu" \
  -H 'Origin: https://untrusted.example' \
  -H 'Access-Control-Request-Method: GET'
```

Expected responses are `401` (missing admin JWT), `400` (missing required fields), and `400` (malformed JSON). Untrusted `OPTIONS` requests do not receive `Access-Control-Allow-Origin` for `https://untrusted.example`. Never run heavy load tests against the shared public demo.

## Write tests (lab account only)

1. Submit a reservation with a verified email or SES mailbox simulator, booking 1 to 90 days ahead and at least 30 minutes before arrival.
2. Record the returned `UUID`, log into `/admin`, confirm and then cancel the booking, refresh, and verify the DynamoDB record and `slots` counter.
3. Replay the identical `UUID` to confirm idempotency without double-counting guests.
4. For real DynamoDB concurrency validation, submit concurrent requests exceeding 24 total guests against a single lab slot and verify the final seat count stops at 24.
5. Clean up only the test `UUID`s created (cancel first to release seats before deleting test items); never wipe the full table or commit tokens or personal data.

## Planned load and PITR restore drills (lab roadmap)

For load testing, warm up a lab endpoint at `1 req/s` (`GET /menu`) for 30 seconds, then sustain `5 req/s` for 5 minutes while recording `p50`, `p95`, `5xx`/`429` rates, and `Lambda Throttles`. The target is `p95` under 2 seconds and fewer than 1% system errors, aborting if `5xx` exceeds 1% or sustained throttling occurs.

For a PITR restore drill, enable Point-in-Time Recovery on a lab table, create sample items, restore to a new table, measure time to `ACTIVE`, verify keys and seat counters, and re-bind TTL, IAM, and alarms before switching lab traffic ([AWS DynamoDB PITR Tutorial](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery.Tutorial.html)). Accessibility, keyboard lightbox navigation, mobile viewports, and Windows Chrome/Edge rendering still require direct hands-on checks.
