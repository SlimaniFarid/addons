# sf_equipment_rental readiness

- Module: `sf_equipment_rental`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-09
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base/mail/contacts/account)
- Tests: `--test-enable --test-tags /sf_equipment_rental` => **15 tests, 0 failed, 0 error(s) (existing module test suite repaired: tests __init__ import, account.company_id removal in test setUp, model_create_multi decorators, sequence fallback per company, ir.config_parameter get_str compat, multi-company search-based isolation test)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional record/state view, equipment, inspections, maintenance) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and maintained: EUR 25.95 (rich multi-model rental operations with tiered pricing, inspections, damages, maintenance and reports).
- Fixed junk security group, empty tests __init__, account.account company_id domains, sequence company fallback, get_param v20 compat. Additional equipment/inspection/maintenance screens captured.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional state/record view)
- `static/description/screenshot_04.png` (equipment list)
- `static/description/screenshot_05.png` (inspections list)
- `static/description/screenshot_06.png` (maintenance list)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
