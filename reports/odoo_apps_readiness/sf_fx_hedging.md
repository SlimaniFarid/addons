# sf_fx_hedging readiness

- Module: `sf_fx_hedging`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-14
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base,account,mail)
- Tests: `--test-enable --test-tags /sf_fx_hedging` => **3 tests, 0 failed, 0 error(s) (new module test suite, identical on v18/v19/v20)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional hedge record view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 11.95 (FX exposure snapshots + forward hedge workflow + settlement gain/loss).
- Fixed settlement conversion-rate call signature, removed junk security group, added module tests, and ported v19/v20 (chatter/kanban/rule).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional hedge record view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
