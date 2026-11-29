# Static Attachments Directory (`static/files/`)

Thư mục này lưu trữ toàn bộ tệp đính kèm phục vụ tải xuống trực tiếp trong Proposal, Worklog và 14 mô-đun Workshop.

## Cấu trúc thư mục hiện tại

- `1-Worklog/` — Tệp CSV nhật ký công việc 12 tuần (`worklog-12-tuan-template.csv`).
- `2-Proposal/` — Bảng dự toán chi phí (`aurel-cost-estimate.csv`) và sơ đồ kiến trúc XML (`AUREL-Architecture.xml`).
- `5-Workshop/cloudformation/` — Template AWS SAM & CloudFormation (`template.yaml`, `artifacts.yaml`, `amplify.yaml`, `amplify-codecommit.yaml`, `observability.json`).
- `5-Workshop/architecture/` — Sơ đồ kiến trúc & giám sát (`AUREL-Architecture.xml`, `AUREL-Architecture.drawio`, `AUREL-Monitoring.drawio`).
- `5-Workshop/scripts/` — Python helper scripts (`bootstrap-admin.py`, `configure-api-logs.py`, `create-calculator-estimate.py`).
- `5-Workshop/cost/` — Dữ liệu giả định, CSV bảng giá và kết quả API AWS Pricing Calculator.
- `5-Workshop/evidence/` — Bộ tệp JSON ghi nhận kiểm thử backend, HTTP, menu, gallery, monitoring và video demo.
- `5-Workshop/submission/` — Tệp tóm tắt dự án của nhóm (`AUREL-Project-Summary.md`).
