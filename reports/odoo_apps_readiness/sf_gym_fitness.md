# sf_gym_fitness readiness

- Module: `sf_gym_fitness`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-15
- VM: 192.168.137.96 (Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs, deps base,mail,contacts)
- Tests: `--test-enable --test-tags /sf_gym_fitness` => **12 tests, 0 failed, 0 error(s) (module test suite with minimal v19/v20 compat fixes; identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, additional subscription record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 25.95 (gym memberships/plans/sessions/attendance/payments with alerts).
- Fixed create() sequence fallback + model_create_multi for v19/v20, hardened tests for group_ids/report-signature/company-rule compat, and refreshed index/support/screenshots.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional subscription record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
