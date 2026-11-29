---

title: "Logs, metrics, alarms and runbook"
date: 2026-01-01
weight: 9
chapter: false
pre: " <b> 5.9. </b> "

---

## Observability configuration

The `aurel-observability` stack provisions a CloudWatch Dashboard, four CloudWatch Alarms, and a dedicated HTTP API access log group. API stage `$default` access logging is attached through the AWS CLI, so re-apply the script if stage settings are recreated.

![AUREL observability pipeline](/images/5-Workshop/monitoring.svg)

Attached resources: [observability.json](/files/5-Workshop/cloudformation/observability.json) · [configure-api-logs.py](/files/5-Workshop/scripts/configure-api-logs.py) · [AUREL-Monitoring.drawio](/files/5-Workshop/architecture/AUREL-Monitoring.drawio) · [monitoring.json](/files/5-Workshop/evidence/monitoring.json).

## Reproduce the setup

```bash
aws cloudformation deploy --stack-name aurel-observability \
  --template-file observability.json \
  --parameter-overrides ApiId=YOUR_API_ID FunctionName=YOUR_FUNCTION_NAME

python3 configure-api-logs.py --api-id YOUR_API_ID

aws cloudwatch describe-alarms --alarm-name-prefix aurel-observability-
aws logs tail /aurel/aurel-observability/http-api --since 10m
aws logs tail /aws/lambda/aurel-backend-api --since 10m
```

API access logs capture metadata only (`requestId`, `requestTime`, `routeKey`, `status`, `responseLength`, `integrationLatency`) with a 14-day retention policy. They never log `Cookie`, `Authorization`, or form payloads.

## Metrics and four alarms

| Alarm | Metric / Statistic | Trigger threshold | Operator response |
| --- | --- | --- | --- |
| `LambdaErrors` | `AWS/Lambda Errors` (Sum) | `>= 1` in 5 minutes | Inspect Lambda timeout or runtime errors in logs |
| `LambdaThrottles` | `AWS/Lambda Throttles` (Sum) | `>= 1` in 5 minutes | Review concurrency quota and burst traffic |
| `Api5xx` | `AWS/ApiGateway 5xx` (Sum) | `>= 1` in 5 minutes | Correlate `requestId` across API access logs and Lambda logs |
| `ApiLatency` | `AWS/ApiGateway Latency` (Average) | `>= 2000 ms` over 2 consecutive 5-min periods | Check cold starts, DynamoDB latency, SES calls, or traffic spikes |

> Note: `TreatMissingData` is set to `notBreaching` (idle systems stay `OK`), and `Average` latency alarms do not measure `p95`. Because caught handler errors returning JSON `500` may not increment `LambdaErrors`, `Api5xx` gives necessary coverage.

![CloudWatch metric chart retrieved via GetMetricWidgetImage](/images/5-Workshop/cloudwatch-api.png)

*Chart retrieved from CloudWatch via `GetMetricWidgetImage`. Recorded `4xx` counts come from intentional negative validation and auth tests (`400`/`401`).*

## Evidence and notification boundaries

[monitoring.json](/files/5-Workshop/evidence/monitoring.json) records stack status, alarm thresholds, log configuration, and `SetAlarmState` transition tests (`ALARM` to `OK`) on `Api5xx`.

`AlarmActions` and `OKActions` are currently empty because no SNS subscription is attached. To send alerts outside the AWS Console, attach an SNS topic with confirmed email subscriptions and test delivery.

## Incident runbook

1. Identify the triggered alarm, time window, and request volume; separate client `4xx` input or auth errors from `5xx` server failures.
2. Locate `requestId` in HTTP API access logs and match timestamps with Lambda logs, `Duration`, and `Throttles`.
3. If an issue follows a recent release, check the commit or Amplify job and roll back through CI/CD; never delete the DynamoDB table.
4. For Amazon SES errors, check sandbox limits, verified sender identity, and quotas; reservations remain stored in `/admin` without re-submitting duplicate UUIDs.
5. After remediation, verify valid and negative endpoints, confirm alarms return to `OK`, and log the root cause and preventive fix.

## References
- [Monitor HTTP APIs with Amazon CloudWatch](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-metrics.html)
- [Configure logging for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-logging.html)
- [CloudWatch SetAlarmState API](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_SetAlarmState.html)
