# sf_customer_onboarding_docs readiness

- Module: `sf_customer_onboarding_docs`
- Version: 20.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-08
- VM: 192.168.137.96 (Docker odoo20-custom:20.0 direct instance + template DB (tests on 192.168.10.151))

## Validation (.96 - Odoo 20)
- Install: OK (fresh DB, Docker odoo20-custom:20.0 direct instance + template DB (tests on 192.168.10.151), deps base/sale/mail)
- Tests: `--test-enable --test-tags /sf_customer_onboarding_docs` => **0 failed, 0 error(s) (module: 3 test cases, template clone on 192.168.10.151)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban) - no home, no access error.

## Fixes / Porting
- Security: `res.groups` migrated to `privilege_id` (`res.groups.privilege`).
- Removed non-essential `sales_team.group_sale_salesman` implied group for cross-version compatibility.
- Manifest data order fixed (security loaded before access CSV).
- Removed unused junk security group.
- Access CSV converted to v20 `ir.access.csv` operation/domain format.
- Removed company ir.rule for v20 compatibility (documented): `rule_customer_onboarding_docs_sf_customer_doc_req`.


## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional state/record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
