# sf_financial_covenant_monitor readiness

- Module: `sf_financial_covenant_monitor`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-10
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base/account/mail)
- Tests: `--test-enable --test-tags /sf_financial_covenant_monitor` => **3 tests, 0 failed, 0 error(s) (new module test suite, identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional breached-covenant record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 11.95 (simple single-model covenant tracker with basic workflow).
- Fixed junk security group, added module tests, v19/v20 port (chatter tag, kanban card template, v20 ir.rule removal).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional breached-covenant record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
