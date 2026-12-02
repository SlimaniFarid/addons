# sf_agriculture readiness

- Module: `sf_agriculture`
- Version: 18.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-02T15:00:28.938504+00:00

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo18, db `sf96_test_agri18`)
- Tests: `--test-enable --test-tags /sf_agriculture` => **11 tests, 0 failed, 0 error** (9 post-tests, 1196 queries)
- Demo screenshots: captured on .96 with demo data (Farms, Plots, Campaign form, Harvests) - no home, no access error, no empty UI.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01_plots.png`
- `static/description/screenshot_02_campaign.png`
- `static/description/screenshot_03_harvest.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png` (redone)

## Notes
- Security cleaned: removed stray `group_id` group.
- v19/v20: to be validated and pushed separately per branch workflow.
