# sf_gifts_hospitality readiness

- Module: `sf_gifts_hospitality`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-14
- VM: 192.168.137.96 (Docker odoo:18.0/19.0/20.0 direct instances on VM96 + template DBs)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0/19.0/20.0 direct instances on VM96 + template DBs, deps base,mail,contacts)
- Tests: `--test-enable --test-tags /sf_gifts_hospitality` => **5 tests, 0 failed, 0 error(s) (cross-version test suite; v18 also validated with original module tests after fixes: 10/0/0)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional gift/hospitality record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 17.95 (anti-bribery gifts/hospitality register with approval threshold, workflow, reports, settings).
- Fixed activity-schedule mixin (xmlid/int handling), sequence fallback, and v20 config-parameter compatibility; removed junk security group; refreshed index/support/screenshots.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional gift/hospitality record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
