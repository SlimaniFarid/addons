# sf_anniversary_reminders readiness

- Module: `sf_anniversary_reminders`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-06
- VM: 192.168.137.96 (Docker Odoo 18)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo18, deps base/hr/mail)
- Tests: `--test-enable --test-tags /sf_anniversary_reminders` => **2 tests, 0 failed, 0 error**
- Demo screenshots: captured on .96 with demo data (anniversary/birthday records, form, kanban) - no home, no access error.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`

## Notes
- Added real TransactionCase tests; removed unused junk group from security.
- v19/v20: to be validated and pushed separately per branch workflow.
