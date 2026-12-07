# sf_customer_onboarding readiness

- Module: `sf_customer_onboarding`
- Version: 20.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-07
- VM: 192.168.137.96 (Docker odoo20-custom:20.0)

## Validation (.96 - Odoo 20)
- Install: OK (fresh DB, Docker odoo20-custom:20.0, deps base/sale/mail)
- Tests: `--test-enable --test-tags /sf_customer_onboarding` => **3 tests, 0 failed, 0 error(s)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban) - no home, no access error.

## Fixes / Porting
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
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
