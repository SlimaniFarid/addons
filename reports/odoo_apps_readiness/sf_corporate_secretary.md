# sf_corporate_secretary readiness

- Module: `sf_corporate_secretary`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-06
- VM: 192.168.137.96 (Docker Odoo 18)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo18, deps base/mail/contacts)
- Tests: `--test-enable --test-tags /sf_corporate_secretary` => **10 tests, 0 failed, 0 error**
- Demo screenshots: captured on .96 with demo data (meetings, meeting form, formalities) - no home, no access error.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`

## Notes
- Removed unused junk group from security; kept existing module tests.
- v19/v20: to be validated and pushed separately per branch workflow.
