# sf_freight_audit readiness

- Module: `sf_freight_audit`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-13
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base,mail,account,stock)
- Tests: `--test-enable --test-tags /sf_freight_audit` => **12 tests, 0 failed, 0 error(s) (existing module test suite, identical on v18/v19/v20; tests hardened for deterministic rate grid and v20 binary/group APIs)**
- Demo screenshots: captured on .96 with demo data (list, form, additional audited invoice record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 25.95 (carrier contracts/rate grid, invoice audit engine, findings, disputes/credit-note flow, CSV import, cron).
- Fixed audit transition guard (draft->matched/discrepancy), phantom-matching guard when delivery tracking field is absent, activity/group/company-domain compat, v19/v20 unique-constraint compat, and hardened import/binary handling.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional audited invoice record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
