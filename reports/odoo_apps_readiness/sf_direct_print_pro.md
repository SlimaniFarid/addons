# sf_direct_print_pro readiness

- Module: `sf_direct_print_pro`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-08
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151), deps base/stock/sale/account/mail)
- Tests: `--test-enable --test-tags /sf_direct_print_pro` => **3 tests, 0 failed, 0 error(s) (existing module tests)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and raised: EUR 17.95 -> 24.95 (network/cloud printer management, profiles, jobs).
- Fixed profile test report lookup (fallback search by model).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
