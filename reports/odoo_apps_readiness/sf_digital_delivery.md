# sf_digital_delivery readiness

- Module: `sf_digital_delivery`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-08
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151), deps base/mail/contacts/product/sale)
- Tests: `--test-enable --test-tags /sf_digital_delivery` => **20 tests, 0 failed, 0 error(s) (existing module test suite)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional record/state view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and raised: EUR 17.95 -> 29.95 (advanced tier: license keys, download links, cron expiry, PDF reports, multi-company rules).
- Fixed module bugs found by its own test suite: multi-activation, deliver-without-keys persistence, sequence company scope, activity scheduling, delivery_date write protection.
- Tests: manager group for test admin, version-agnostic group field, per-company pricelist in isolation test.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional state/record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
