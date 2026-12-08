# sf_employee_loans readiness

- Module: `sf_employee_loans`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-08
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 192.168.10.151), deps base/hr)
- Tests: `--test-enable --test-tags /sf_employee_loans` => **10 tests, 0 failed, 0 error(s) (existing module test suite)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional record/state view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and raised: EUR 17.95 -> 24.95 (loan schedules, interest, approval workflow, balance tracking).
- Fixed tests group-field compatibility and emails; added kanban view.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional state/record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
