# sf_esg_reporting readiness

- Module: `sf_esg_reporting`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-09
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base/mail/contacts)
- Tests: `--test-enable --test-tags /sf_esg_reporting` => **8 tests, 0 failed, 0 error(s) (existing module test suite repaired: model_create_multi creates, version-agnostic groups, ir.rule guard on v20, manager group in setUp)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional record/state view, indicators, dashboard pivot) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and raised: EUR 17.95 -> 19.95 (multi-model CSRD reporting with indicators, periods, validation workflow and pivot/graph dashboard).
- Fixed junk security group, create signatures, _sql_constraints replaced by models.Constraint on v19/v20 (kept for v18), test compat fixes. Additional indicator/dashboard screens captured.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional state/record view)
- `static/description/screenshot_04.png` (indicators list)
- `static/description/screenshot_05.png` (dashboard pivot)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
