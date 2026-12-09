# sf_events readiness

- Module: `sf_events`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-09
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base/mail/contacts/account)
- Tests: `--test-enable --test-tags /sf_events` => **14 tests, 0 failed, 0 error(s) (existing module test suite repaired: model_create_multi decorators + api/_ imports, activity mixin xmlid resolution + date_done dedup, manager group in setUp, version-agnostic groups, report action refs, ir.rule guard on v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional record/state view, registrations, sessions) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 25.95 (rich multi-model events management with sessions, registrations, expenses and reports).
- Fixed junk security group, settings action target=inline (v19/v20 parse), create signatures, activity scheduling compat, ir.config_parameter get_str compat. Additional registration/session screens captured.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional state/record view)
- `static/description/screenshot_04.png` (registrations list)
- `static/description/screenshot_05.png` (sessions list)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
