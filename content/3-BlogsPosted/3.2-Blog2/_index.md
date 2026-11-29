---
title: "Lambda and SQS: Why successful work can run again"
menuTitle: "Blog 2"
date: 2026-11-05
weight: 2
chapter: false
pre: " <b> 3.2. </b> "
---

| Field | Information |
| --- | --- |
| Title | Lambda and SQS: Why successful work can run again |
| Author | Cao Trần Cát Minh (FantasticFive Team) |
| Published date | 05/11/2026 (Vietnam time) |
| Community | [AWS Study Group VN: Original Post](https://www.facebook.com/groups/660548818043427/posts/2326372234794402/) |
| Tags | `#AWS` `#AWSStudyGroup` `#FCAJ` `#FirstCloudAIJourney` `#AWSLambda` `#AmazonSQS` `#Serverless` `#DistributedSystems` |

> Scope note: The experiments described here are proposed designs with no measured benchmark results, and do not claim a deployed SQS pipeline inside AUREL.

An order-processing or sensor-data backend often acknowledges incoming work quickly and processes it asynchronously through Amazon SQS and AWS Lambda. The tricky failure mode is partial failure: earlier messages in a batch succeed before a later message throws an error.

## 1. At-least-once delivery in Lambda and SQS

An SQS event source mapping polls messages and invokes Lambda in batches. Successfully processed messages are deleted, yet delivery remains at-least-once, so duplicates stay possible and applications must tolerate repeat runs.

Consider a 10-message batch where the sixth fails. Under default failure handling, the whole batch can reappear after the visibility timeout, including the five earlier messages whose business updates already succeeded. Unconditional counter increments or inserts will therefore run twice.

## 2. Partial batch responses (`ReportBatchItemFailures`)

Partial batch responses let Lambda report only the failed items instead of retrying the entire batch:

- Enable `ReportBatchItemFailures` on the SQS event source mapping.
- Return a `batchItemFailures` list containing the failed message identifiers.

Updating the handler code alone without enabling the setting on the event source mapping does not prevent full-batch retries.

```json
{
  "batchItemFailures": [
    { "itemIdentifier": "message-id-06" }
  ]
}
```

## 3. Why idempotency still matters

Cutting unnecessary retries does not remove the need for idempotency. Systems still need a business request identifier and state transitions designed for concurrent workers as well as crashes between a database write and a completion marker. A separate check-then-write sequence can race. External side effects like sending an email cannot join the database transaction, so document and test that boundary explicitly instead of promising strict exactly-once behavior.

## 4. Proposed experiment, cost, and security checks

A clean test mixes valid messages, deliberately failing messages, and duplicate business IDs. Compare invocation and message counts against final business records, and check that repeated failures reach the configured Dead-Letter Queue (DLQ). Function timeout, queue visibility timeout, and redrive policy must be tuned together.

Persistent poison messages drive up Lambda compute and CloudWatch logging charges. Scope the execution role strictly to the target queue and result store, and keep sensitive payloads out of logs.

## 5. Reference architecture

![SQS event source mapping configuration](/images/3-BlogsPosted/blog2-lambda-sqs.png)

*Image: AWS Documentation, event source mapping setup in the SQS tutorial (reference diagram, not a personally executed test).*

## References
- [AWS Lambda Developer Guide: Using Lambda with Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html)
- [AWS Lambda Developer Guide: Partial batch error handling](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)
- [AWS Lambda Developer Guide: SQS configuration for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html)
- [AWS Lambda Tutorial: SQS Event Source Mapping Example](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs-example.html)
