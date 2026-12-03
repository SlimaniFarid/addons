# sf_ai_demand_forecast readiness

- Module: `sf_ai_demand_forecast`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-03
- VM: 192.168.137.96 (Docker Odoo 18)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo18, db `sf96_sfaidf18`, deps base/stock/sale)
- Tests: `--test-enable --test-tags /sf_ai_demand_forecast` => **6 tests, 0 failed, 0 error** (checkpoint .96 validation)
- Demo screenshots: captured on .96 with demo data (trained model, predictions, training logs) - no home, no access error.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02_predictions.png`
- `static/description/screenshot_03_logs.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`

## Notes
- Security cleaned; tests import/init fixed; icon redone.
- v19/v20: to be validated and pushed separately per branch workflow.
