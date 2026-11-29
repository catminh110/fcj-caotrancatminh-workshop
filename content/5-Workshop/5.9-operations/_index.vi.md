---

title: "Logs, Metrics, Alarms và runbook"
date: 2026-01-01
weight: 9
chapter: false
pre: " <b> 5.9. </b> "

---

## Cấu hình giám sát bổ sung

Stack `aurel-observability` tạo một CloudWatch Dashboard, 4 CloudWatch Alarms và Log Group riêng cho HTTP API. Stage `$default` của API Gateway bật access log qua AWS CLI; nếu lần deploy sau làm thay đổi stage, cần chạy lại script gắn access log.

![Luồng giám sát bổ sung AUREL](/images/5-Workshop/monitoring.svg)

Tài nguyên đính kèm: [observability.json](/files/5-Workshop/cloudformation/observability.json) · [configure-api-logs.py](/files/5-Workshop/scripts/configure-api-logs.py) · [AUREL-Monitoring.drawio](/files/5-Workshop/architecture/AUREL-Monitoring.drawio) · [monitoring.json](/files/5-Workshop/evidence/monitoring.json).

## Tái lập cấu hình

```bash
aws cloudformation deploy --stack-name aurel-observability \
  --template-file observability.json \
  --parameter-overrides ApiId=YOUR_API_ID FunctionName=YOUR_FUNCTION_NAME

python3 configure-api-logs.py --api-id YOUR_API_ID

aws cloudwatch describe-alarms --alarm-name-prefix aurel-observability-
aws logs tail /aurel/aurel-observability/http-api --since 10m
aws logs tail /aws/lambda/aurel-backend-api --since 10m
```

Log API chỉ lưu metadata (`requestId`, `requestTime`, `routeKey`, `status`, `responseLength`, `integrationLatency`) với thời hạn giữ 14 ngày; không lưu `Cookie`, `Authorization` hay nội dung biểu mẫu.

## Metrics và 4 cảnh báo (Alarms)

| Alarm | Metric / Statistic | Điều kiện kích hoạt | Hướng xử lý |
| --- | --- | --- | --- |
| `LambdaErrors` | `AWS/Lambda Errors` (Sum) | `>= 1` trong 5 phút | Kiểm tra timeout hoặc runtime exception trong Lambda log |
| `LambdaThrottles` | `AWS/Lambda Throttles` (Sum) | `>= 1` trong 5 phút | Đối chiếu quota concurrency và giảm burst tải |
| `Api5xx` | `AWS/ApiGateway 5xx` (Sum) | `>= 1` trong 5 phút | Truy vết `requestId` giữa HTTP API access log và Lambda log |
| `ApiLatency` | `AWS/ApiGateway Latency` (Average) | `>= 2000 ms` trong 2 cửa sổ 5 phút liên tiếp | Kiểm tra cold start, DynamoDB latency, SES hoặc lưu lượng |

> Lưu ý: `TreatMissingData` đặt là `notBreaching` nên hệ thống không có traffic vẫn hiện `OK`, và chỉ số `Average` của `ApiLatency` không thay thế `p95`. Do handler bắt lỗi trả JSON `500` có thể không làm tăng `LambdaErrors`, cảnh báo `Api5xx` là lớp phát hiện cần thiết.

![Biểu đồ trích xuất từ CloudWatch GetMetricWidgetImage](/images/5-Workshop/cloudwatch-api.png)

*Biểu đồ lấy qua `GetMetricWidgetImage` từ CloudWatch. Các mã `4xx` xuất hiện trong thời gian test phản ánh những request âm tính (`400`/`401`) chủ động gửi khi kiểm thử.*

## Bằng chứng và giới hạn cảnh báo hiện tại

Tệp [monitoring.json](/files/5-Workshop/evidence/monitoring.json) ghi lại trạng thái stack, ngưỡng cảnh báo, cấu hình log và kết quả thử nghiệm `SetAlarmState` chuyển `Api5xx` sang `ALARM` rồi về `OK`.

Hiện `AlarmActions` và `OKActions` đang để trống vì chưa gắn SNS email subscription. Để nhận cảnh báo ra ngoài AWS Console, cần tạo SNS Topic, xác nhận subscription từ email người nhận và kiểm thử luồng gửi thư thực tế.

## Runbook xử lý sự cố

Khi có cảnh báo kích hoạt, mình thực hiện kiểm tra lần lượt theo 5 bước sau:

1. Xác định tên alarm kích hoạt, cửa sổ thời gian và lưu lượng; tách riêng lỗi người dùng `4xx` với lỗi hệ thống `5xx`.
2. Tra `requestId` trong HTTP API access log, đối chiếu mốc thời gian với Lambda log, `Duration` và `Throttles`.
3. Nếu lỗi phát sinh ngay sau khi deploy mới, đối chiếu commit hoặc Amplify job rồi rollback bản ổn định qua pipeline, không xóa bảng DynamoDB.
4. Nếu lỗi gửi email Amazon SES, kiểm tra giới hạn sandbox, trạng thái verify của sender và quota; yêu cầu đặt bàn đã lưu trong trang admin nên tránh tạo UUID mới chỉ để gửi lại thư.
5. Sau khi khắc phục, kiểm tra lại request hợp lệ lẫn không hợp lệ, theo dõi metric trở về ổn định và ghi nguyên nhân gốc rễ.

## Tài liệu tham khảo
- [Monitor HTTP APIs with Amazon CloudWatch](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-metrics.html)
- [Configure logging for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-logging.html)
- [CloudWatch SetAlarmState API](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_SetAlarmState.html)
