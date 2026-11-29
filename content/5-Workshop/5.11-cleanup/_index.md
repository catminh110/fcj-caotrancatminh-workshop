---

title: "Resource cleanup"
date: 2026-01-01
weight: 11
chapter: false
pre: " <b> 5.11. </b> "

---

## Principles and inventory

> Follow this sequence on your own lab account. Do not tear down the shared demo deployment unless decommissioning is intended.

Running `cloudformation delete-stack` leaves several resources behind because the DynamoDB table, S3 Media bucket, S3 Artifacts bucket, and CodeCommit repository use `DeletionPolicy: Retain`. Inventory all physical IDs and back up any needed data before deleting stacks:

```bash
aws cloudformation list-stack-resources --stack-name aurel-backend
aws cloudformation list-stack-resources --stack-name aurel-frontend
aws cloudformation list-stack-resources --stack-name aurel-artifacts
aws cloudformation list-stack-resources --stack-name aurel-observability
```

## Lab cleanup sequence

1. Stop active pipelines and builds, and record `AppId` plus all physical resource IDs.
2. Delete the frontend stack (`aurel-frontend`) and wait for `DELETE_COMPLETE`. CodeCommit remains retained.
3. Delete the backend stack (`aurel-backend`) and wait for completion. Cognito User Pool, SES identity, HTTP API, Lambda, and stack-owned log groups are removed; the DynamoDB table and S3 Media bucket stay retained.
4. Delete the observability stack (`aurel-observability`) to remove CloudWatch Alarms, Dashboard, and the HTTP API access log group.
5. Empty and delete `Retain` S3 buckets, clearing all object versions, delete markers, and incomplete multipart uploads (`aws s3 rm --recursive` leaves historical versions intact).
6. Manually delete the retained DynamoDB table and CodeCommit repository from your inventory, and check for retained manual backups or exports.
7. Empty the artifacts bucket and delete `aurel-artifacts`.
8. Audit Amplify logs, any SNS subscriptions, and regions outside `ap-southeast-1`, then verify AWS Cost Explorer and Billing drop to zero ongoing usage.

```bash
aws cloudformation delete-stack --stack-name aurel-frontend
aws cloudformation wait stack-delete-complete --stack-name aurel-frontend

aws cloudformation delete-stack --stack-name aurel-backend
aws cloudformation wait stack-delete-complete --stack-name aurel-backend

aws cloudformation delete-stack --stack-name aurel-observability
aws cloudformation wait stack-delete-complete --stack-name aurel-observability
```

> Avoid wildcard automation when deleting `Retain`-protected resources so you do not remove data outside lab scope.

## References
- [AWS CloudFormation: DeletionPolicy attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html)
- [Amazon S3: Emptying a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/empty-bucket.html)
