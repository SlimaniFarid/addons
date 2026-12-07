# sf_customer_feedback_analytics readiness

- Module: `sf_customer_feedback_analytics`
- Version: 19.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-07
- VM: 192.168.137.96 (Docker odoo:19.0)

## Validation (.96 - Odoo 19)
- Install: OK (fresh DB, Docker odoo:19.0, deps base/sale/mail)
- Tests: `--test-enable --test-tags /sf_customer_feedback_analytics` => **1 test, 0 failed, 0 error(s) (3 test cases)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban) - no home, no access error.

## Porting / fixes
- Fixed model field default (`action_priority` default set to 'medium').
- Security: `res.groups` migrated to `privilege_id` (`res.groups.privilege`).
- Removed non-essential `sales_team.group_sale_salesman` implied group for cross-version compatibility.
- Manifest data order fixed (security loaded before access CSV).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
