# sf_hr_onboarding readiness

- Module: `sf_hr_onboarding`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-15
- VM: 192.168.137.96 (Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0/19.0/20.0 direct instances on VM96 (tests also validated on VM151 v19/v20) + template DBs, deps base,hr,mail)
- Tests: `--test-enable --test-tags /sf_hr_onboarding` => **9 tests, 0 failed, 0 error(s) (module test suite, identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional program record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 17.95 (HR onboarding/offboarding programs with templates, tasks, and alerts).
- Fixed invalid task notes field on generation, added mail.activity/thread support for late-task alerts, fixed group users/user_ids compat, removed junk group, ported v19/v20, refreshed index/support/screenshots.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional program record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
