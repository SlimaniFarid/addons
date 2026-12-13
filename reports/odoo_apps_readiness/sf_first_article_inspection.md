# sf_first_article_inspection readiness

- Module: `sf_first_article_inspection`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-13
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base/mrp/stock/mail/maintenance)
- Tests: `--test-enable --test-tags /sf_first_article_inspection` => **7 tests, 0 failed, 0 error(s) (existing module test suite, identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional in-progress report view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 25.95 (multi-model FAI workflow with characteristics, nonconformances, and approvals).
- Fixed approval workflow to create a single default approval (consistent with approval test flow), added missing maintenance dependency, added v19/v20 Constraint compat, and made approval refresh post to report chatter safely.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional in-progress report view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
