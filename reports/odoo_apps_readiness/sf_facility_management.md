# sf_facility_management readiness

- Module: `sf_facility_management`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-10
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base/mail)
- Tests: `--test-enable --test-tags /sf_facility_management` => **3 tests, 0 failed, 0 error(s) (new module test suite, identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional site record view, booking form view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and raised: EUR 17.95 (multi-model site/room/booking with calendar and conflict detection; was 11.95).
- Fixed junk security group, added module tests, v19/v20 port (chatter tag, v20 ir.rule removal).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional site record view)
- `static/description/screenshot_04.png` (booking form view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
