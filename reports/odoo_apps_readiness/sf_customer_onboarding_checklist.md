# sf_customer_onboarding_checklist readiness

- Module: `sf_customer_onboarding_checklist`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-08
- VM: 192.168.137.96 (Docker odoo:18.0)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0, deps base/sale/mail)
- Tests: `--test-enable --test-tags /sf_customer_onboarding_checklist` => **1 test, 0 failed, 0 error(s) (3 test cases executed)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban) - no home, no access error.

## Fixes / Porting
- Added minimal real `TransactionCase` test.
- Removed unused junk security group where present.
- Manifest data order fixed (security loaded before access CSV) where required.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
