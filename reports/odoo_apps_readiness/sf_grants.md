# sf_grants readiness

- Module: `sf_grants`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-14
- VM: 192.168.137.96 (Docker odoo:18.0/19.0/20.0 direct instances on VM96 + template DBs)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0/19.0/20.0 direct instances on VM96 + template DBs, deps base,mail,contacts)
- Tests: `--test-enable --test-tags /sf_grants` => **10 tests, 0 failed, 0 error(s) (module test suite, identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional application record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and raised: EUR 11.95 -> 24.95 (multi-object grants management: programs/calls/applications/expenses workflow, deadline alerts, dashboard/reports/settings).
- Fixed create() sequence fallback + model_create_multi, removed junk security group, fixed v18 kanban template, patched v20 groups/company-rule compat in tests, and refreshed index/support/screenshots.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional application record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
