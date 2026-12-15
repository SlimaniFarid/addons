# sf_hse_management readiness

- Module: `sf_hse_management`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-15
- VM: 192.168.137.96 (Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs, deps base,hr)
- Tests: `--test-enable --test-tags /sf_hse_management` => **10 tests, 0 failed, 0 error(s) (module test suite, identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional incident record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 25.95 (HSE incidents/inspections/risk/permits/PPE).
- Fixed inspection checklist item auto-generation on create, hardened tests (email/group compat), ported v19/v20 rules, refreshed index/support/screenshots.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional incident record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
