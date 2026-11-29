---

title: "Worklog Tuần 10"
date: 2026-01-01
weight: 10
chapter: false
pre: " <b> 1.10. </b> "

---

## 1. Mục tiêu tuần
- Hoàn thiện tính năng upload ảnh món ăn trực tiếp lên **Amazon S3** riêng tư qua Presigned URL và chỉnh sửa thực đơn trực quan.
- Xây dựng tài liệu kỹ thuật dự án (`docs/guide.md`, `README.md`), kiểm thử tự động với Vitest và khởi tạo website báo cáo thực tập Hugo.

## 2. Công việc triển khai

| Thứ | Công việc triển khai | Ngày bắt đầu (DD/MM/YYYY) | Ngày hoàn thành (DD/MM/YYYY) | Tài liệu tham khảo |
| --- | --- | --- | --- | --- |
| Thứ 2 | - Phát triển tính năng upload ảnh món ăn trực tiếp lên S3 riêng tư qua Presigned URL<br>- Hoàn thiện giao diện thêm/sửa món trực quan trong trang Admin (`Add photo uploads and visual menu editing`) | 16/11/2026 | 16/11/2026 | [AUREL Restaurant Repo](https://github.com/ndthuy21/aurel-restaurant) |
| Thứ 3 | - Lên văn phòng AWS, check-in đúng giờ<br>- Hoàn thiện tài liệu kỹ thuật `docs/guide.md` và sơ đồ kiến trúc AWS trên `README.md`<br>- Thiết lập website báo cáo thực tập Hugo (`fcj-caotrancatminh-workshop`) | 17/11/2026 | 17/11/2026 | [Workshop Portfolio Repo](https://github.com/catminh110/fcj-caotrancatminh-workshop) |
| Thứ 4 | Xây dựng phương án triển khai dự phòng qua AWS CodeCommit (`infra/artifacts.yaml`, `infra/amplify-codecommit.yaml`) không phụ thuộc GitHub token | 18/11/2026 | 18/11/2026 | [AWS CodeCommit User Guide](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) |
| Thứ 5 | Viết và chạy bộ unit/integration test bằng **Vitest** (`tests/`) cho các luồng xác thực, kiểm tra sức chứa đặt bàn và DynamoDB mock | 19/11/2026 | 19/11/2026 | [DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) |
| Thứ 6 | - Chạy kiểm thử tự động `pnpm check` và `pnpm test:smoke` để xác minh toàn bộ luồng hoạt động ổn định trên bản production cục bộ<br>- Thứ 7 (`21/11/2026`): Tham dự **AWS Student Community Day Vietnam 2026** tại văn phòng AWS (tầng 26 Bitexco), tham gia minigame **Quiz Quest** / **Word Quest** và nhận quà trên sân khấu | 20/11/2026 | 21/11/2026 | [Vitest Documentation](https://vitest.dev/guide/) |

## 3. Kết quả đạt được
- Hoàn thành tính năng quản lý ảnh món ăn trên Amazon S3 riêng tư bằng Presigned URLs và giao diện quản trị trực quan.
- Hoàn thiện tài liệu kỹ thuật `docs/guide.md`, phương án triển khai dự phòng CodeCommit và khởi tạo xong khung website báo cáo Hugo.
- Vượt qua toàn bộ các bài kiểm thử TypeScript, Vitest unit/integration tests và HTTP smoke tests (`pnpm check`, `pnpm test:smoke`).
