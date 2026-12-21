# sf_key_account_plans readiness

- Module: `sf_key_account_plans`
- Version: 20.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-21
- VM: 192.168.137.96 (Docker odoo20, DB template-clone test; real screenshots on VM96)
- Price: 11.95 EUR (maintained; reasonable for key account/JBP planning workflow)

## Validation
- VM96 v18 install/tests: OK (fresh DB clone from template, Docker odoo18, deps base,sale,mail)
- VM151 v19 tests: OK (fresh DB clone from sf151_tpl19)
- VM151 v20 tests: OK (fresh DB clone from sf151_tpl20)
- This version tests: `--test-enable --test-tags /sf_key_account_plans` => **0 failed, 0 error(s) of 2 tests (4 tests total)**
- Demo screenshots: captured on VM96 (real, per-version) with demo key account plans; no home, no access error, no empty UI.

## Fixes / Porting
- Added minimal real `TransactionCase` tests (workflow + refresh business action).
- Removed unused junk security group `group_id`.
- Fixed overdue compute dependency to include `review_date`.
- v19/v20 ported (chatter/views/access/security/manifest adjustments as needed; v20 incompatible company rule handled per project rule).
- Added/kept support section in `static/description/index.html` with `mailto:tech5262@gmail.com` (professional, no invented promises).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png`
- `static/description/index.html`
- `static/description/icon.png`
- `static/description/banner.png`
