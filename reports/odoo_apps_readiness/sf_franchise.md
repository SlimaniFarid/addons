# sf_franchise readiness

- Module: `sf_franchise`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-13
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base,mail,contacts,account)
- Tests: `--test-enable --test-tags /sf_franchise` => **16 tests, 0 failed, 0 error(s) (existing module test suite, identical on v18/v19/v20; test hardened for v20 group/config-parameter API)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional contract record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and raised: EUR 17.95 -> EUR 24.95 (contracts + sales declarations + royalty calculation + invoicing/payment tracking + cron/reminders).
- Fixed junk security group, v20 config-parameter get/set compat, activity mixin schedule compat, account/journal company-domain compat, and hardened multi-company test for v20 rule-less port.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional contract record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
