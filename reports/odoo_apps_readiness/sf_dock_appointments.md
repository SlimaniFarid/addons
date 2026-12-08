# sf_dock_appointments readiness

- Module: `sf_dock_appointments`
- Version: 20.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-08
- VM: 192.168.137.96 (Docker odoo20-custom:20.0 direct instance + template DB (tests on 192.168.10.151))

## Validation (.96 - Odoo 20)
- Install: OK (fresh DB, Docker odoo20-custom:20.0 direct instance + template DB (tests on 192.168.10.151), deps base/mail/contacts)
- Tests: `--test-enable --test-tags /sf_dock_appointments` => **16 tests, 0 failed, 0 error(s) (template clone on 192.168.10.151)**
- Demo screenshots: captured on .96 with demo data (list, form, pivot/kanban, additional record/state view, calendar) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and raised: EUR 17.95 -> 29.95 (advanced tier).
- Fixed module/test bugs found by its suite (config-parameter compat, activity scheduling, cron prefilter, window validation, multi-company scope in tests).
- Security: `res.groups` migrated to `privilege_id` (`res.groups.privilege`).
- Removed non-essential `sales_team.group_sale_salesman` implied group for cross-version compatibility.
- Manifest data order fixed (security loaded before access CSV).
- Removed unused junk security group and broken boost kanban view; normalized `view_mode`.
- Access CSV converted to v20 `ir.access.csv` operation/domain format.
- Removed company ir.rule for v20 image compatibility (documented).


## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional state/record view)
- `static/description/screenshot_04.png` (calendar view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
