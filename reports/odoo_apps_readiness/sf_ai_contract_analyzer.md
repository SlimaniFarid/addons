# sf_ai_contract_analyzer readiness

- Module: `sf_ai_contract_analyzer`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-02T16:02:57.520817+00:00

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo18, db `sf96_test_ai18`, deps base/mail/account/hr/fleet)
- Tests: `--test-enable --test-tags /sf_ai_contract_analyzer` => **4 tests, 0 failed, 0 error**
- Demo screenshots: captured on .96 with demo data (contracts, obligations, alerts, contract form) - no home, no access error.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01_obligations.png`
- `static/description/screenshot_02_alerts.png`
- `static/description/screenshot_03_form.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png` (redone)

## Notes
- Fixed `tests/__init__.py` to import tests; adjusted tests to provide required `attachment_id`.
- v19/v20: to be validated and pushed separately per branch workflow.
