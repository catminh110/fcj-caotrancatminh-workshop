---

title: "COST: Dự toán và tối ưu chi phí"
date: 2026-01-01
weight: 10
chapter: false
pre: " <b> 5.10. </b> "

---

## Kịch bản tải và phương pháp dự toán

Nhóm mình lập dự toán cho region Asia Pacific (Singapore, `ap-southeast-1`), đơn vị USD/tháng, chưa tính VAT, AWS Credits, Free Tier hay chiết khấu dài hạn.

Kịch bản giả định mỗi tháng gồm `10.000` lượt truy cập, `100.000` API requests, `100.000` SSR requests (`200 ms`, `0.5 GB`) và `20 GB` truyền tải frontend. Backend có `100.000` lượt gọi Lambda (`200 ms`, `0.25 GB` = `5.000 GB-giây`), `5` tài khoản admin Cognito, `1.000` email SES, bảng DynamoDB `0.1 GB` (`3.2 triệu RRU` dự phòng strong consistency cho `GET /menu` trả 100 món; `20.000 WRU` gồm limiter và transaction), `2 GB` S3, `0.25 GB` CloudWatch ingest, `4` alarms và `1` dashboard.

## Bảng dự toán chi phí vận hành đầy đủ (26 hạng mục)

| Dịch vụ / Hạng mục | Lượng sử dụng | Đơn giá (USD) | Chi phí / tháng (USD) |
| --- | --- | --- | ---: |
| Amplify build | `30` phút | `0.01` | `$0.3000` |
| Amplify storage | `1` GB-tháng | `0.023` | `$0.0230` |
| Amplify transfer | `20` GB | `0.15` | `$3.0000` |
| Amplify SSR requests | `100,000` requests | `0.0000003` | `$0.0300` |
| Amplify SSR duration | `2.778` GB-giờ | `0.20` | `$0.5556` |
| Lambda arm64 compute | `5,000` GB-giây | `0.0000133334` | `$0.0667` |
| Lambda requests | `100,000` requests | `0.0000002` | `$0.0200` |
| HTTP API requests | `100,000` requests | `0.00000125` | `$0.1250` |
| DynamoDB strong reads | `3,200,000` RRU | `0.0000001425` | `$0.4560` |
| DynamoDB writes | `20,000` WRU | `0.00000071` | `$0.0142` |
| DynamoDB storage | `0.1` GB-tháng | `0.285` | `$0.0285` |
| DynamoDB PITR | `0.1` GB-tháng | `0.228` | `$0.0228` |
| S3 Standard storage | `2` GB-tháng | `0.025` | `$0.0500` |
| S3 PUT | `1,000` requests | `0.000005` | `$0.0050` |
| S3 GET | `10,000` requests | `0.0000004` | `$0.0040` |
| Cognito Essentials | `5` MAU | `0.015` | `$0.0750` |
| SES Essentials outbound | `1,000` emails | `0.00016` | `$0.1600` |
| CloudWatch logs ingestion | `0.25` GB | `0.70` | `$0.1750` |
| CloudWatch log storage | `0.1` GB-tháng | `0.03` | `$0.0030` |
| CloudWatch standard alarms | `4` alarm-tháng | `0.10` | `$0.4000` |
| CloudWatch dashboard (allowance) | `1` dashboard-tháng | `3.00` | `$3.0000` |
| Report Amplify transfer | `1` GB | `0.15` | `$0.1500` |
| Report Amplify storage | `0.1` GB-tháng | `0.023` | `$0.0023` |
| API/S3 internet transfer allowance | `1` khoản dự phòng | `2.00` | `$2.0000` |
| CodeCommit allowance | `1` khoản dự phòng | `1.00` | `$1.0000` |
| Report build & SSR allowance | `1` khoản dự phòng | `0.50` | `$0.5000` |
| Tổng ngân sách dự kiến | | | `$12.17` |
| Ngân sách dự phòng (+25%) | | | `$15.21` |

Tệp đính kèm: [aurel-cost-estimate.csv](/files/5-Workshop/cost/aurel-cost-estimate.csv) · [aurel-cost-assumptions.json](/files/5-Workshop/cost/aurel-cost-assumptions.json).

## Kết quả AWS Pricing Calculator (Workload Estimate API)

Mô hình dự toán `AUREL-FCAJ-20261103` được tạo qua API chính thức của AWS Pricing Calculator (`CreateWorkloadEstimate`, trạng thái `VALID` trên cả 20 dòng sử dụng, `BEFORE_DISCOUNTS`, timestamp bảng giá `03/11/2026`, Estimate ID: `5c91cb04-0f41-436d-ae5f-72733aa95e31`).

| Dịch vụ AWS | Chi phí AWS tính (USD/tháng) |
| --- | ---: |
| `AWSAmplify` | `$4.419412` |
| `AmazonCloudWatch` | `$0.578000` |
| `AmazonDynamoDB` | `$0.493000` |
| `AmazonSES` | `$0.160000` |
| `AmazonApiGateway` | `$0.125000` |
| `AWSLambda` | `$0.086667` |
| `AmazonCognito` | `$0.075000` |
| `AmazonS3` | `$0.059000` |
| Tổng 20 dòng mô hình hóa | `$5.996079` |

Mức chênh lệch giữa `$6.00` và `$12.17` đến từ các khoản dự phòng ngoài 20 dòng API gồm `$3.00` CloudWatch dashboard, `$2.00` transfer API/S3, `$1.00` CodeCommit và phần đệm storage/làm tròn.

Tệp kết quả API và script tái lập: [aws-calculator-estimate.json](/files/5-Workshop/cost/aws-calculator-estimate.json) · [aws-calculator-usage.json](/files/5-Workshop/cost/aws-calculator-usage.json) · [aws-calculator-results.csv](/files/5-Workshop/cost/aws-calculator-results.csv) · [create-calculator-estimate.py](/files/5-Workshop/scripts/create-calculator-estimate.py) · [aws-calculator-inputs.json](/files/5-Workshop/cost/aws-calculator-inputs.json).

```bash
# Kiểm tra lại estimate trong tài khoản sở hữu
aws bcm-pricing-calculator get-workload-estimate \
  --region us-east-1 --identifier 5c91cb04-0f41-436d-ae5f-72733aa95e31
aws bcm-pricing-calculator list-workload-estimate-usage \
  --region us-east-1 --workload-estimate-id 5c91cb04-0f41-436d-ae5f-72733aa95e31
```

Estimate trên được tạo và xuất qua AWS Cost Management Console API; chưa có PDF xuất từ giao diện hay public share link trên `calculator.aws`, nên toàn bộ tệp JSON/CSV đầu vào, đầu ra và script tái lập trên tài khoản lab được đính kèm trực tiếp ở trên.

## Chiến lược tối ưu và kiểm soát chi phí

Để giữ chi phí ở mức thấp trong suốt kỳ thực tập, nhóm mình áp dụng 5 nguyên tắc sau:

1. Dùng Lambda, HTTP API và DynamoDB `PAY_PER_REQUEST` giúp chi phí gần bằng `0` khi không có traffic, tránh chi phí EC2, RDS hay NAT Gateway chạy 24/7.
2. Nén ảnh món ăn sang WebP và self-host WOFF2 fonts để giảm dung lượng truyền tải qua Amplify.
3. Đặt S3 Lifecycle 30 ngày cho tiền tố `uploads/` và CloudWatch Log Retention 14 ngày để giới hạn dung lượng lưu trữ phát sinh theo thời gian.
4. Tách repository báo cáo Hugo khỏi repository ứng dụng để việc sửa tài liệu không kích hoạt bản build Amplify có tính phí.
5. Bật AWS Budgets cảnh báo theo ngưỡng chi phí và thực hiện dọn dẹp các tài nguyên `Retain` sau khi kết thúc lab theo [Mục 5.11](../5.11-cleanup/).

## Tài liệu tham khảo
- [AWS Pricing Calculator Documentation](https://docs.aws.amazon.com/cost-management/latest/userguide/pricing-calculator.html)
- [AWS Amplify Pricing](https://aws.amazon.com/amplify/pricing/)
- [Amazon CloudWatch Pricing](https://aws.amazon.com/cloudwatch/pricing/)
- [Amazon SES Pricing](https://aws.amazon.com/ses/pricing/)
