# sf_field_dispatch_board readiness

- Module: `sf_field_dispatch_board`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-10
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base/mail/account/stock)
- Tests: `--test-enable --test-tags /sf_field_dispatch_board` => **3 tests, 0 failed, 0 error(s) (module test suite repaired, identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional in-progress ticket view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 17.95 (dispatch workflow module with assignment/scheduling/chatter; scope kept to implemented features).
- Fixed broken confirm workflow (draft-state bug), duplicate access IDs, junk security group, and replaced broken tests; softened manifest claims to match actual functionality.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional in-progress ticket view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
