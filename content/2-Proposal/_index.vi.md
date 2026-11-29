---
title: "AUREL: Serverless Restaurant Platform"
menuTitle: "Bản đề xuất"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 2. </b> "
---

**Giải pháp AWS Serverless cho website và quản lý đặt bàn nhà hàng**

| Hạng mục | Thông tin |
| --- | --- |
| Tên đề tài | AUREL: Serverless Restaurant Platform |
| Tác giả / Nhóm | Cao Trần Cát Minh, Nhóm FantasticFive |
| AWS Region | Asia Pacific (Singapore), `ap-southeast-1` |
| Dịch vụ AWS | AWS Amplify Hosting, Amazon API Gateway (HTTP API), AWS Lambda, Amazon DynamoDB, Amazon S3, Amazon Cognito, Amazon SES, Amazon CloudWatch, AWS CodeCommit, AWS SAM / CloudFormation |
| Ngân sách ước tính / tháng | `$12.17/tháng` (ngân sách vận hành đầy đủ), `$6.00/tháng` (20 dòng mô hình hóa trên AWS Pricing Calculator) |
| Live Demo | [https://main.d2rkhtb7c0k5r7.amplifyapp.com](https://main.d2rkhtb7c0k5r7.amplifyapp.com) |
| Mã nguồn ứng dụng | [github.com/ndthuy21/aurel-restaurant](https://github.com/ndthuy21/aurel-restaurant) |

## 1. Tóm tắt điều hành

AUREL là ứng dụng web nhà hàng nhóm mình phát triển theo mô hình AWS Serverless, kết hợp giao diện Next.js (App Router, SSR) trên AWS Amplify Hosting với backend gồm Amazon API Gateway (HTTP API), AWS Lambda, Amazon DynamoDB, Amazon Cognito, Amazon S3, Amazon SES và Amazon CloudWatch.

Trong đồ án này, nhóm mình tập trung giải quyết ba nghiệp vụ chính của một nhà hàng quy mô nhỏ: giới thiệu thực đơn 100 món ăn Việt Nam có tìm kiếm không dấu và lọc món chay; tiếp nhận yêu cầu đặt bàn bền vững kèm chống gửi trùng bằng UUID và giữ chỗ theo khung giờ bằng giao dịch có điều kiện trên DynamoDB; và cung cấp cổng quản trị xác thực qua Cognito JWT để nhân viên cập nhật trạng thái đặt bàn, sửa thực đơn, tải ảnh món ăn lên S3 riêng tư và theo dõi log, metric, alarm trên CloudWatch.

## 2. Tuyên bố vấn đề

| Khía cạnh | Chi tiết |
| --- | --- |
| Vấn đề hiện tại | Nhà hàng nhỏ thường giới thiệu món ăn trên mạng xã hội nhưng nhận đặt bàn rời rạc qua tin nhắn, điện thoại hoặc biểu mẫu đơn lẻ. Nhân viên khó tổng hợp yêu cầu, khách không biết yêu cầu đã được ghi nhận hay chưa, mỗi lần sửa thực đơn phải cập nhật thủ công ở nhiều nơi, và nhiều yêu cầu gửi cùng lúc dễ làm vượt sức chứa khung giờ. |
| Giải pháp đề xuất | Gom toàn bộ luồng xem thực đơn, gửi đặt bàn/liên hệ và quản trị vào một ứng dụng web serverless trên AWS. Dữ liệu lưu theo mô hình Single-Table trên DynamoDB, API quản trị bảo vệ bằng Cognito và JWT Authorizer, còn vận hành được giám sát qua CloudWatch. Đề tài kết hợp phát triển ứng dụng thực tế với quản trị hạ tầng cloud. |
| Lợi ích và ROI kỳ vọng | Không phải thuê và bảo trì máy chủ chạy 24/7 nhờ Lambda, HTTP API và DynamoDB On-Demand tính phí theo lượt dùng; hạ tầng tái lập qua AWS SAM / CloudFormation; giảm thất thoát yêu cầu đặt bàn và giữ chi phí vận hành thử nghiệm ở mức thấp (`$6.00` đến `$12.17/tháng`). |

## 3. Kiến trúc giải pháp

![Kiến trúc website AUREL trên AWS Singapore](/images/2-Proposal/aurel-architecture.jpg)

### Luồng hoạt động chính (1 đến 7)

1. Khách hàng và quản trị viên tải giao diện Next.js trên AWS Amplify Hosting qua HTTPS.
2. Quản trị viên đăng nhập qua tầng Next.js BFF (`/api/admin/login`), gọi Amazon Cognito User Pool (`USER_PASSWORD_AUTH`) và lưu access token trong cookie `HttpOnly`, `Secure`, `SameSite=Strict`.
3. API công khai (`GET /menu`, `POST /reservations`, `POST /contact`) đi thẳng từ trình duyệt tới Amazon API Gateway (HTTP API); mọi yêu cầu `/admin/*` đi qua BFF kèm JWT Authorizer kiểm tra chữ ký và nhóm `admin`.
4. API Gateway gọi AWS Lambda (`Node.js 22`, `arm64`, `256 MB`) chạy với IAM Execution Role giới hạn theo tài nguyên.
5. Lambda đọc ghi Amazon DynamoDB (Single-Table `pk`/`sk`, bật SSE, PITR và TTL) và cấp S3 Presigned URL (`PUT`/`GET`) cho bucket Amazon S3 Media đang bật Block Public Access và chặn kết nối non-TLS.
6. Sau khi transaction lưu đặt bàn thành công trong DynamoDB, Lambda gửi email xác nhận tiếp nhận qua Amazon SES (trong giới hạn SES sandbox).
7. Amazon CloudWatch thu thập API Gateway access logs, Lambda logs, dashboard và 4 alarms. Mã nguồn ứng dụng đi qua AWS CodeCommit hoặc GitHub để kích hoạt Amplify Build, còn backend triển khai bằng AWS CLI / SAM / CloudFormation qua S3 Artifacts bucket.

Chi tiết từng thành phần xem ở [Mục 5.3: Kiến trúc và luồng dữ liệu](../5-workshop/5.3-architecture/) và cấu hình giám sát ở [Mục 5.9: Logs, Metrics, Alarms và runbook](../5-workshop/5.9-operations/).

### Dịch vụ AWS sử dụng

AWS Amplify Hosting (`WEB_COMPUTE`) chạy ứng dụng Next.js 15 SSR và tầng BFF giữ cookie phiên quản trị. Amazon API Gateway (HTTP API) định tuyến các API công khai, bảo vệ tuyến `/admin/*` bằng Cognito JWT Authorizer và giới hạn tải ở mức `10 req/s`, burst `20`. AWS Lambda xử lý nghiệp vụ, kiểm tra đầu vào bằng Zod, thực thi transaction đặt bàn và sinh S3 Presigned URL.

Về dữ liệu và vận hành, Amazon DynamoDB lưu `menu`, `reservations`, `contacts`, `slots` (giới hạn 24 khách mỗi khung giờ) và `limits` (rate limiting có TTL) trong một bảng duy nhất. Amazon S3 giữ ảnh món ăn riêng tư (`menu-images/`, thư mục thử nghiệm `uploads/` hết hạn sau 30 ngày) và artifact triển khai SAM. Amazon Cognito quản lý tài khoản và nhóm `admin`; Amazon SES gửi email tiếp nhận đặt bàn; Amazon CloudWatch lưu log, dashboard và cảnh báo; AWS SAM / CloudFormation cùng CodeCommit quản lý hạ tầng mã hóa và CI/CD.

## 4. Triển khai kỹ thuật và phạm vi hệ thống

Ứng dụng gồm 7 trang (`/` trang chủ, `/about` câu chuyện, `/gallery` không gian, `/menu` thực đơn 100 món, `/reservation` đặt bàn, `/contact` liên hệ, `/admin` quản trị), CRUD thực đơn, cập nhật trạng thái đặt bàn, tải ảnh món ăn từ dashboard lên S3 riêng tư và gửi email tiếp nhận trong phạm vi SES sandbox. Thanh toán trực tuyến, POS, sơ đồ bàn vật lý, thời lượng dùng bữa chồng lấn, tài khoản khách hàng, đa chi nhánh và SLA thương mại nằm ngoài phạm vi đề tài.

Trích đoạn định nghĩa bảng DynamoDB trong `infra/template.yaml` (AWS SAM):

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
Description: AUREL regional restaurant API

Resources:
  Table:
    Type: AWS::DynamoDB::Table
    DeletionPolicy: Retain
    Properties:
      BillingMode: PAY_PER_REQUEST
      AttributeDefinitions:
        - { AttributeName: pk, AttributeType: S }
        - { AttributeName: sk, AttributeType: S }
      KeySchema:
        - { AttributeName: pk, KeyType: HASH }
        - { AttributeName: sk, KeyType: RANGE }
      SSESpecification: { SSEEnabled: true }
      PointInTimeRecoverySpecification: { PointInTimeRecoveryEnabled: true }
      TimeToLiveSpecification: { AttributeName: expires, Enabled: true }
```

Lệnh kiểm tra, build và triển khai stack backend với AWS SAM:

```bash
pnpm build:lambda
sam validate --lint --template-file infra/template.yaml
sam build --template-file infra/template.yaml
sam deploy --guided --stack-name aurel-backend --region ap-southeast-1
```

## 5. Lộ trình và mốc triển khai

| Giai đoạn | Đầu ra chính | Trạng thái / Mốc |
| --- | --- | --- |
| Giai đoạn 1: Thiết kế và phát triển local | Giao diện các trang, service layer (`FileStore`), Zod validation, Vitest | Có mã nguồn và kết quả kiểm tra `02 đến 03/11` |
| Giai đoạn 2: Triển khai hạ tầng AWS | Stack `aurel-artifacts`, `aurel-backend`, `aurel-frontend`, tài khoản Cognito admin, seed 100 món | Có bằng chứng triển khai ngày `03/11` và `10/11` |
| Giai đoạn 3: Hoàn thiện nội dung và tính năng ảnh | Font tiếng Việt self-hosted, 100 món ăn, ảnh không gian, upload ảnh món lên S3 (`17/11`) | Amplify jobs 3 đến 5 thành công; phát hành `v1.1.0` |
| Giai đoạn 4: Tài liệu, giám sát và dự toán | Báo cáo song ngữ, sơ đồ kiến trúc, CloudWatch alarms và dự toán AWS Pricing Calculator | Hoàn thiện tài liệu trong [Mục 5: Workshop](../5-workshop/) |
| Giai đoạn 5: Rà soát và nộp báo cáo | Website báo cáo song ngữ, file tóm tắt nhóm `.md` và sơ đồ kiến trúc `.xml` | Sẵn sàng nộp trước hạn `30/11/2026` |

## 6. Ước tính ngân sách và tệp đính kèm

Kịch bản dự toán được nhóm mình tính cho `10.000` lượt truy cập mỗi tháng, `100.000` API requests, `100.000` SSR requests, `20 GB` lưu lượng phân phối frontend, Lambda `256 MB / 200 ms`, `1.000` email SES và `5` tài khoản quản trị viên.

Trên AWS Pricing Calculator API tại region Singapore (`ap-southeast-1`, Estimate ID `5c91cb04-0f41-436d-ae5f-72733aa95e31`), workload estimate gồm 20 dòng sử dụng đạt trạng thái `VALID` với tổng chi phí mô hình hóa là `$5.996079/tháng`. Khi cộng thêm các khoản dự phòng cho dashboard CloudWatch, băng thông bổ sung, CodeCommit và làm tròn, ngân sách vận hành đầy đủ là `$12.17/tháng`, hoặc `$15.21/tháng` nếu dự phòng thêm 25%. Dự toán được xuất qua API dưới dạng JSON/CSV và chưa có public share URL hay PDF xuất từ Console.

| Dịch vụ AWS | Chi phí mô hình Calculator (USD/tháng) |
| --- | ---: |
| AWS Amplify | `$4.419412` |
| Amazon CloudWatch | `$0.578000` |
| Amazon DynamoDB | `$0.493000` |
| Amazon SES | `$0.160000` |
| Amazon API Gateway | `$0.125000` |
| AWS Lambda | `$0.086667` |
| Amazon Cognito | `$0.075000` |
| Amazon S3 | `$0.059000` |
| Tổng cộng (20 dòng sử dụng) | `$5.996079` |

Chi tiết đơn giá từng dòng xem tại [Mục 5.10: COST và tối ưu chi phí](../5-workshop/5.10-cost/), kèm hai tệp tải xuống: [bảng dự toán chi phí AUREL (CSV)](/files/2-Proposal/aurel-cost-estimate.csv) và [sơ đồ kiến trúc AWS (XML)](/files/2-Proposal/AUREL-Architecture.xml).

## 7. Đánh giá rủi ro

| Rủi ro | Ảnh hưởng | Kiểm soát hiện có và hướng giảm thiểu |
| --- | --- | --- |
| SES Sandbox | Khách chưa verify email không nhận được thư | Lưu đặt bàn vào DynamoDB trước khi gửi mail, ghi rõ giới hạn sandbox và xin production access khi chạy thật |
| Gửi email lỗi sau khi ghi DB | Có yêu cầu đặt bàn nhưng khách không nhận thư | Admin vẫn xem được yêu cầu trong dashboard; đề xuất Outbox + SQS + DLQ để thử lại |
| Tranh chấp chỗ đồng thời | Nguy cơ nhận quá sức chứa 24 khách mỗi khung giờ | Dùng DynamoDB Transaction (`TransactWriteItems`) cập nhật bộ đếm và tạo yêu cầu có điều kiện |
| Lạm dụng hoặc spam API | Tăng tải và phát sinh phí Lambda/DynamoDB | Kiểm tra Zod, trường honeypot, Rate Limiting theo IP/email lưu bằng TTL và API Gateway throttling (`10 req/s`, burst `20`); chưa bật WAF |
| Tài khoản vận hành quyền rộng | Tăng phạm vi ảnh hưởng nếu lộ thông tin đăng nhập | Runtime role của Lambda giới hạn theo từng tài nguyên; chuyển tài khoản vận hành khỏi root sang SSO hoặc IAM role tạm thời |
| Thiếu minh chứng kiểm thử | Không đủ căn cứ chấm điểm | Duy trì checklist bằng chứng JSON và ảnh chụp thực tế, không dùng số liệu ước đoán |
| Bỏ sót tài nguyên `Retain` | Tiếp tục phát sinh phí sau khi xóa CloudFormation stack | Lập danh sách kiểm kê và thực hiện xóa thủ công S3/DynamoDB/CodeCommit theo [Mục 5.11](../5-workshop/5.11-cleanup/) |

## 8. Kết quả kỳ vọng

| Mục tiêu | Tiêu chí đo được | Phương pháp kiểm chứng |
| --- | --- | --- |
| Giới thiệu nhà hàng | 7 trang hoạt động ổn định qua HTTPS | Kiểm tra mã HTTP và nội dung HTML |
| Thực đơn | 100 món ăn, tìm kiếm không dấu, phân trang 12 món mỗi trang | Kiểm tra API `/menu`, dữ liệu seed và unit test hàm lọc |
| Đặt bàn | Ghi bền vững, UUID chống trùng, giới hạn 24 khách mỗi khung giờ | Service unit tests, DynamoDB Transaction và kiểm tra trên AWS |
| Phân quyền | Public không đọc được dữ liệu admin; bắt buộc access token và nhóm `admin` | Negative tests (`401`/`403`), Cognito và JWT Authorizer |
| Tái lập | Có mã nguồn, `pnpm-lock.yaml`, SAM/CFN templates và hướng dẫn từ môi trường trống | Build local và validate template (tái tạo trên AWS account mới cần kiểm chứng thêm) |
| Vận hành | Có log tập trung, metric, 4 alarms và runbook xử lý sự cố | Bằng chứng CloudWatch tại [Mục 5.9](../5-workshop/5.9-operations/) |

Mục tiêu cho lần thử tải tiếp theo là giữ API `p95` dưới 2 giây ở tải `5 req/s` trong 5 phút và tỷ lệ lỗi hệ thống dưới 1%. Đây là chỉ tiêu dự kiến cho đợt load test sắp tới, chưa phải số đo đã đạt.

## Tài liệu tham khảo
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
- [AWS Pricing Calculator](https://calculator.aws/)
- [Quy định Project FCAJ HCM](https://hcm-rules.awsfcaj.com/project)
