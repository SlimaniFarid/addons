# sf_ai_demand_forecast readiness

- Module: `sf_ai_demand_forecast`
- Version: 19.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-03
- VM: 192.168.137.96 (Docker Odoo 19)

## Validation (.96 - Odoo 19)
- Install: OK (fresh DB, Docker odoo19, db `sf96_sfaidf19*`, deps base/stock/sale)
- Tests: `--test-enable --test-tags /sf_ai_demand_forecast` => **4 tests, 0 failed, 0 error**
- Demo screenshots: captured on .96 with demo data (trained model, predictions, training logs) - no home, no access error.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02_predictions.png`
- `static/description/screenshot_03_logs.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`

## Notes
- v19 port: security migrated to `res.groups.privilege` + `privilege_id`; constraint migrated to `models.Constraint`.
- v20: to be validated and pushed separately per branch workflow.
