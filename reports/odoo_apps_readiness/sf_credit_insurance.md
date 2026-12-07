# sf_credit_insurance readiness

- Module: `sf_credit_insurance`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-07
- VM: 192.168.137.96 (Docker odoo:18.0)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo18, deps base/account/mail)
- Tests: `--test-enable --test-tags /sf_credit_insurance` => **1 test, 0 failed, 0 error(s)** (3 test cases executed)
- Demo screenshots: captured on .96 with demo data (policies list, policy form, claims list) - no home, no access error.

## Fixes applied (quality)
- Added minimal real `TransactionCase` test (policy/buyer/claim flow).
- Removed unused junk security group.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
