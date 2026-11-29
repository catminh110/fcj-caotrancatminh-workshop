---
title: "Optimising Athena: Data layout can matter more than SQL changes"
menuTitle: "Blog 3"
date: 2026-11-08
weight: 3
chapter: false
pre: " <b> 3.3. </b> "
---

| Field | Information |
| --- | --- |
| Title | Optimising Athena: Data layout can matter more than SQL changes |
| Author | Cao Trần Cát Minh (FantasticFive Team) |
| Published date | 08/11/2026 (Vietnam time) |
| Community | [AWS Study Group VN: Original Post](https://www.facebook.com/groups/660548818043427/posts/2327599394671686/) |
| Tags | `#AWS` `#AWSStudyGroup` `#FCAJ` `#FirstCloudAIJourney` `#AmazonAthena` `#AmazonS3` `#DataEngineering` `#CostOptimization` |

> Scope note: The experiments outlined here are proposed designs with no measured benchmark results.

When Amazon Athena queries Amazon S3 under scan-based billing, reducing the bytes read per query lowers both runtime and cost. Because Athena supports multiple pricing modes, production estimates should still verify which billing option is active.

## 1. Columnar storage with Apache Parquet

Apache Parquet stores data by column rather than by row. Queries selecting only a few fields can skip unrelated columns instead of scanning entire CSV lines. Parquet block metadata also lets predicate pushdown skip row groups outside filter bounds, though broad scans benefit less than selective lookups.

## 2. Narrowing scan scope via S3 partitioning

Partitioning limits the physical S3 prefixes read for a query. With daily logs stored under date directories (such as `year=2026/month=11/day=08/`), predicates on the partition key restrict Athena to relevant days. Creating date-named folders alone is not enough: table definitions and Glue/Athena partition metadata must match that directory layout.

## 3. Proposed three-layout comparison

Keep contents and column types identical across three layouts: unpartitioned CSV (baseline), unpartitioned Parquet, and date-partitioned Parquet.

Evaluate three query shapes (selective daily column reads, monthly aggregations, and broad full-table scans) while recording bytes scanned, execution duration, and result equivalence across repeated runs with result reuse controlled.

## 4. Trade-offs: small files, conversion overhead, and security

Overly granular partitions or thousands of small files add S3 file-open and metadata overhead that eats into scan savings, so partition keys must reflect real query filters. Full cost accounting also includes format conversion compute, duplicate optimised S3 storage, and pipeline maintenance. In lab exercises, use public datasets, scope IAM to the test bucket, and clean up intermediate files and query outputs after capturing measurements.

## 5. Reference architecture

![Reference pipeline for CloudFront log analytics](/images/3-BlogsPosted/blog3-athena-parquet.jpg)

*Image: AWS Big Data Blog, reference log analytics pipeline illustrating format conversion and partitioning concepts.*

## References
- [Amazon Athena Pricing](https://aws.amazon.com/athena/pricing/)
- [Amazon Athena User Guide: Columnar Storage Formats](https://docs.aws.amazon.com/athena/latest/ug/columnar-storage.html)
- [Amazon Athena User Guide: Partitioning Data](https://docs.aws.amazon.com/athena/latest/ug/partitions.html)
- [AWS Big Data Blog: Top 10 Performance Tuning Tips for Amazon Athena](https://aws.amazon.com/blogs/big-data/top-10-performance-tuning-tips-for-amazon-athena/)
- [AWS Big Data Blog: Analyze Amazon CloudFront Access Logs at Scale](https://aws.amazon.com/blogs/big-data/analyze-your-amazon-cloudfront-access-logs-at-scale/)
