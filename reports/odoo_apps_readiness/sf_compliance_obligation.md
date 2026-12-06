# sf_compliance_obligation readiness

- Module: `sf_compliance_obligation`
- Version: 20.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-06
- VM: 192.168.137.96 (Docker Odoo 20)

## Validation (.96 - Odoo 20)
- Install: OK (fresh DB, Docker odoo20, deps base/sale/mail)
- Tests: `--test-enable --test-tags /sf_compliance_obligation` => **4 tests, 0 failed, 0 error**
- Demo screenshots: captured on .96 with demo data (obligations, form, kanban) - no home, no access error.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`

## Notes
- v20 port: security privilege; `ir.access.csv` operation/domain format.
