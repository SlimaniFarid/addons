# sf_cpq_configurator readiness

- Module: `sf_cpq_configurator`
- Version: 19.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-07
- VM: 192.168.137.96 (Docker odoo:19.0)

## Validation (.96 - Odoo 19)
- Install: OK (fresh DB, Docker odoo:19.0, deps base/sale/product/mail)
- Tests: `--test-enable --test-tags /sf_cpq_configurator` => **8 tests, 0 failed, 0 error(s)**
- Demo screenshots: captured on .96 with demo data (configurations list, configuration form, attributes list) - no home, no access error.

## Porting / fixes
- Security: `res.groups` migrated to `privilege_id` (`res.groups.privilege`).
- Views: `tree` -> `list`, removed deprecated `states`, normalized `view_mode`.
- Menus merged into views file to avoid action xmlid resolution issue on v19/v20 load order.
- SQL constraints converted to `models.Constraint` (v19/v20 compatible); removed junk `_RefreshBusiness` mixin code in option model.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
