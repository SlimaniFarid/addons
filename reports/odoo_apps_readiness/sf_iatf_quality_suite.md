# sf_iatf_quality_suite readiness

- Module: `sf_iatf_quality_suite`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-16
- VM: 192.168.137.96 (Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs, deps base,maintenance,mrp,stock,mail,product)
- Tests: `--test-enable --test-tags /sf_iatf_quality_suite` => **2 tests, 0 failed, 0 error(s) (smoke test suite: FMEA workflow + Control Plan create/review; executed on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional FMEA record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 25.95 (broad IATF 16949 toolchain: FMEA, Control Plan, APQP, PPAP, MSA, SPC).
- Added real smoke tests, ported v19/v20 (chatter/kanban/rules/report cleanup; fixed v20 old-style kanban cards), refreshed index/support/screenshots.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional FMEA record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
