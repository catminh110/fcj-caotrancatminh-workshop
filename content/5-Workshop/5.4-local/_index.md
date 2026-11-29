---

title: "Step 1: Local setup and checks"
date: 2026-01-01
weight: 4
chapter: false
pre: " <b> 5.4. </b> "

---

## Prepare the source code

Clone the [GitHub repository (`aurel-restaurant`)](https://github.com/ndthuy21/aurel-restaurant) (or [download the GitHub ZIP archive](https://github.com/ndthuy21/aurel-restaurant/archive/refs/heads/main.zip)) and run from the root folder containing `package.json`:

```bash
git clone https://github.com/ndthuy21/aurel-restaurant.git
cd aurel-restaurant
corepack enable
corepack prepare pnpm@11.25.0 --activate
pnpm install --frozen-lockfile
pnpm setup
pnpm dev
```

Open `http://127.0.0.1:3000`. The `pnpm setup` script generates a random local admin password and session secret inside `.env.local` if missing. The default local admin email is `admin@aurel.local` (read the generated password locally and never commit it to Git or reports). Local mode runs on a single-process `FileStore` (`.data/aurel.json`).

## Pre-deployment verification

Stop the dev server before running smoke tests if the port is in use. The smoke suite launches on port `3100` against isolated temporary data:

```bash
pnpm check
pnpm build
pnpm test:smoke
```

`pnpm check` runs TypeScript type-checking (`tsc --noEmit`), the Vitest unit/integration suite, and Lambda/seed bundling (`scripts/build-lambda.mjs`). Automated tests verify business rules, authorization boundaries, the 24-guest slot cap, accent-insensitive search, and pagination. Local DynamoDB transaction tests use mocks, so they do not replace live AWS verification.

Manually verify searching `"pho"` and `"phở"`, switching category filters, stepping through pagination, submitting valid and invalid reservations, signing into `/admin`, and updating reservation statuses.

## Self-hosted fonts and imagery

Noto Sans and Noto Serif WOFF2 fonts covering Vietnamese glyphs are bundled via `next/font/local` (with zero runtime requests to Google Fonts), falling back to `Segoe UI / Arial / Georgia`. WebP dish images reside in `public/images/` with full attributions in `PHOTO-CREDITS.md` and `SPACE-PHOTO-CREDITS.md`.
