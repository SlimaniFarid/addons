# sf_fixed_assets readiness

- Module: `sf_fixed_assets`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-13
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base/account/mail)
- Tests: `--test-enable --test-tags /sf_fixed_assets` => **8 tests, 0 failed, 0 error(s) (existing module test suite, test_05 aligned to posted-depreciation model; identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, additional asset record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 17.95 (multi-model asset/category/depreciation lifecycle module).
- Fixed ValidationError import in depreciation constraint, added v19/v20 Constraint compat for category uniqueness, and corrected book value to use posted depreciation lines (test aligned).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional asset record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
