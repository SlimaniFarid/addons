# sf_customer_portal_pro readiness

- Module: `sf_customer_portal_pro`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-08
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151), deps base/website/sale/account/portal/payment/crm)
- Tests: `--test-enable --test-tags /sf_customer_portal_pro` => **1 test, 0 failed, 0 error(s) (3 test cases executed)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional config view) - no home, no access error.

## Fixes / Porting
- Fixed broken existing tests (wrong model/field names, unimported) with a real portal config + ticket TransactionCase.
- Removed unused junk security groups (group_user/group_id/group_system).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional config/record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
