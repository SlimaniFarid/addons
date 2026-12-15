# sf_grievance_tracker readiness

- Module: `sf_grievance_tracker`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-15
- VM: 192.168.137.96 (Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs, deps base,hr,mail)
- Tests: `--test-enable --test-tags /sf_grievance_tracker` => **3 tests, 0 failed, 0 error(s) (new module test suite, identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional grievance record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 11.95 (simple HR grievance tracking workflow).
- Fixed first_contract_date compat, removed junk security group, added module tests, and ported v19/v20 (chatter/kanban).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional grievance record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
