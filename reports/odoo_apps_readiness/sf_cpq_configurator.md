# sf_cpq_configurator readiness

- Module: `sf_cpq_configurator`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-07
- VM: 192.168.137.96 (Docker odoo:18.0)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo18, deps base/sale/product/mail)
- Tests: `--test-enable --test-tags /sf_cpq_configurator` => **8 tests, 0 failed, 0 error(s)**
- Demo screenshots: captured on .96 with demo data (configurations list, configuration form, attributes list) - no home, no access error.

## Fixes applied (quality)
- Made configuration creation batch-compatible (`@api.model_create_multi`) for v19/v20 safety.
- Removed unused junk security group.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
