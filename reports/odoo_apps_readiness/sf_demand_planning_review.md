# sf_demand_planning_review readiness

- Module: `sf_demand_planning_review`
- Version: 20.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-08
- VM: 192.168.137.96 (Docker odoo20-custom:20.0 direct instance + template DB (tests on 192.168.10.151))

## Validation (.96 - Odoo 20)
- Install: OK (fresh DB, Docker odoo20-custom:20.0 direct instance + template DB (tests on 192.168.10.151), deps base/sale/mail)
- Tests: `--test-enable --test-tags /sf_demand_planning_review` => **0 failed, 0 error(s) (module: 3 test cases, template clone on 192.168.10.151)**
- Demo screenshots: captured on .96 with demo data (list, form, pivot/kanban, additional record/state view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed: EUR 11.95 maintained (single-model forecast review log, basic workflow - simple tier).
- Security: `res.groups` migrated to `privilege_id` (`res.groups.privilege`).
- Removed non-essential `sales_team.group_sale_salesman` implied group for cross-version compatibility.
- Manifest data order fixed (security loaded before access CSV).
- Removed unused junk security group.
- Access CSV converted to v20 `ir.access.csv` operation/domain format.


## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional state/record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
