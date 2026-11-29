---

title: "Bước 1: Chạy và kiểm tra local"
date: 2026-01-01
weight: 4
chapter: false
pre: " <b> 5.4. </b> "

---

## Chuẩn bị mã nguồn

Trước tiên, bạn tải mã nguồn từ [kho GitHub `aurel-restaurant`](https://github.com/ndthuy21/aurel-restaurant) (hoặc [tải tệp ZIP từ GitHub](https://github.com/ndthuy21/aurel-restaurant/archive/refs/heads/main.zip)) và chạy các lệnh sau tại thư mục gốc chứa `package.json`:

```bash
git clone https://github.com/ndthuy21/aurel-restaurant.git
cd aurel-restaurant
corepack enable
corepack prepare pnpm@11.25.0 --activate
pnpm install --frozen-lockfile
pnpm setup
pnpm dev
```

Sau đó, bạn mở trình duyệt tại `http://127.0.0.1:3000`. Lệnh `pnpm setup` tự tạo mật khẩu quản trị cục bộ và khóa phiên ngẫu nhiên vào `.env.local` nếu tệp chưa có. Tài khoản admin mặc định ở local là `admin@aurel.local` (mật khẩu nằm trong `.env.local` trên máy, không đưa lên báo cáo hay Git). Chế độ local dùng `FileStore` lưu tại `.data/aurel.json` trên một tiến trình duy nhất.

## Kiểm tra trước khi triển khai

Trước khi chạy smoke test, bạn dừng server `pnpm dev` để giải phóng cổng mạng. Bộ smoke test chạy trên cổng `3100` với dữ liệu tạm riêng:

```bash
pnpm check
pnpm build
pnpm test:smoke
```

Lệnh `pnpm check` chạy kiểm tra kiểu TypeScript (`tsc --noEmit`), bộ unit/integration test Vitest và đóng gói thử bundle Lambda/seed (`scripts/build-lambda.mjs`). Các test kiểm chứng quy tắc nghiệp vụ, phân quyền, sức chứa 24 khách/khung giờ, tìm kiếm không dấu và phân trang; lưu ý unit test transaction DynamoDB ở local dùng mock nên không thay thế kiểm tra trên AWS thật.

Trên trình duyệt, bạn có thể thử tìm `"pho"` và `"phở"`, đổi bộ lọc nhóm món, chuyển trang, gửi form đặt bàn hợp lệ lẫn không hợp lệ, rồi đăng nhập `/admin` và đổi trạng thái đặt bàn để kiểm tra nhanh.

## Font chữ và hình ảnh tự lưu trữ

Bộ font Noto Sans và Noto Serif với đầy đủ glyph tiếng Việt được nhúng qua `next/font/local` (không gọi Google Fonts CDN khi chạy), kèm fallback `Segoe UI / Arial / Georgia`. Ảnh món ăn định dạng WebP lưu trong `public/images/` kèm ghi chú nguồn và giấy phép trong `PHOTO-CREDITS.md` và `SPACE-PHOTO-CREDITS.md`.
