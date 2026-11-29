---

title: "Kiểm thử và xác thực"
date: 2026-01-01
weight: 8
chapter: false
pre: " <b> 5.8. </b> "

---

## Kết quả kiểm thử đã ghi nhận

Trang chủ AUREL trả HTTP `200`, API công khai `/menu` trả đủ 100 món có ID duy nhất và API quản trị `/admin/*` trả HTTP `401` khi thiếu token xác thực.

| Nhóm kiểm thử | Kết quả đã ghi nhận | Phạm vi và ghi chú |
| --- | --- | --- |
| Local (`pnpm check` và smoke) | 30 unit/integration tests pass; build Lambda và Next.js; 41 HTTP smoke assertions | Chạy trên bản cục bộ tại commit `0d4542a`; transaction DynamoDB dùng mock |
| Backend AWS | 14/14 kiểm tra thành công | Cognito access token, từ chối ID token, lưu/đọc/đổi trạng thái/idempotency đặt bàn, S3 PUT/GET thật, contact |
| Release thực đơn | Public và Admin API đều trả 100 món, 100 ảnh khớp bytes, 7 trang HTTP `200` | Kiểm tra HTTP, assets và phân quyền |
| Release không gian | 12 thẻ, 8 ảnh không gian, 20 assets khớp bytes, menu giữ nguyên 100 món | Kiểm tra HTTP và HTML SSR |
| Font tiếng Việt | 6 file WOFF2; kiểm tra glyph UI và tiếng Việt NFC/NFD | Nhúng qua `next/font/local` |
| Monitoring | Stack `aurel-observability` hoạt động với 4 alarms | Chi tiết tại [Mục 5.9](../5.9-operations/) |

Tệp bằng chứng JSON: [backend-checks.json](/files/5-Workshop/evidence/backend-checks.json) · [menu-checks.json](/files/5-Workshop/evidence/menu-checks.json) · [gallery-checks.json](/files/5-Workshop/evidence/gallery-checks.json) · [live-http-checks.json](/files/5-Workshop/evidence/live-http-checks.json) · [deployment-summary.json](/files/5-Workshop/evidence/deployment-summary.json).

## Các request âm tính có thể tái lập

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

Các lệnh trên lần lượt trả về `401` (thiếu token admin), `400` (thiếu trường bắt buộc) và `400` (JSON không hợp lệ). Với request `OPTIONS` từ origin lạ, phản hồi không trả header `Access-Control-Allow-Origin` cho `https://untrusted.example`. Lưu ý không chạy kiểm thử tải lớn lên đường dẫn demo dùng chung.

## Kiểm thử có ghi dữ liệu (chỉ trên tài khoản lab)

Khi thử các thao tác có ghi dữ liệu trên tài khoản lab riêng của mình, bạn có thể làm theo 5 bước sau:

1. Gửi form đặt bàn với email đã verify hoặc SES mailbox simulator, chọn ngày cách hiện tại 1 đến 90 ngày và trước giờ đến ít nhất 30 phút.
2. Ghi lại `UUID` trả về, đăng nhập `/admin`, xác nhận rồi chuyển sang hủy, tải lại trang và đối chiếu bản ghi trên DynamoDB cùng bộ đếm `slots`.
3. Gửi lại đúng `UUID` cũ để xác minh cơ chế idempotency không tăng thêm số khách.
4. Để thử cạnh tranh thực sự trên DynamoDB, bạn có thể gửi đồng thời nhiều request với tổng số khách vượt 24 trong cùng một khung giờ lab và xác nhận bộ đếm không vượt quá 24.
5. Sau khi kiểm tra xong, dọn đúng các `UUID` đã tạo bằng cách hủy trước để hoàn số ghế rồi xóa bản ghi test; không xóa toàn bộ bảng và không đưa dữ liệu cá nhân hay token vào báo cáo.

## Kịch bản thử tải và khôi phục PITR (đề xuất trên lab)

Để thử tải, làm nóng API lab ở mức `1 req/s` (`GET /menu`) trong 30 giây, sau đó tăng lên `5 req/s` trong 5 phút và ghi nhận `p50`, `p95`, lỗi `5xx`/`429` cùng `Lambda Throttles`. Mục tiêu là `p95` dưới 2 giây và tỷ lệ lỗi hệ thống dưới 1%; dừng ngay nếu `5xx` vượt 1% hoặc bị throttling liên tiếp.

Để diễn tập khôi phục dữ liệu (PITR Restore Drill), bật Point-in-Time Recovery trên bảng lab, tạo bản ghi mẫu, chọn mốc thời điểm khôi phục sang bảng mới, đo thời gian chuyển sang `ACTIVE`, đối chiếu toàn bộ khóa/dữ liệu và cấu hình lại TTL, IAM, Alarm trước khi trỏ ứng dụng sang bảng khôi phục (xem [AWS DynamoDB PITR Tutorial](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery.Tutorial.html)). Về giao diện, cần kiểm tra thêm trực tiếp trên Windows Chrome/Edge, iOS/Android, điều hướng bàn phím lightbox, screen reader và độ tương phản trên màn hình nhỏ.
