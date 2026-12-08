# sf_haccp readiness

- Module: `sf_haccp`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-08
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151), deps base/mail/contacts/hr)
- Tests: `--test-enable --test-tags /sf_haccp` => **9 tests, 0 failed, 0 error(s) (existing module test suite)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional record/state view) - no home, no access error.

## Fixes / Porting
- Pricing: EUR 17.95 unchanged (priority module, price frozen per owner instruction).
- Fixed create() signatures to model_create_multi, validate-result handling, cron manager lookup, test group-field compatibility.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional state/record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
