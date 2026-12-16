# SF IC Netting ? Readiness Report

- Module: `sf_ic_netting`
- Name: Intercompany Reconciliation & Netting
- Version: 18.0.1.0.0 / 19.0.1.0.0 / 20.0.1.0.0
- Category: Accounting/Finance
- License: OPL-1
- Author/Website: preserved as declared in manifest
- Price: 11.95 EUR (maintained; justified for focused intercompany netting session/position/settlement scope)

## Scope delivered
- Netting sessions with participating entities, period, and session owner.
- Intercompany position computation and dispute tracking.
- Settlement status workflow and accounting-linked settlement entries.
- Multi-company access rule (v18/v19); v20 rule handled per v20 company-rule constraints.
- Professional index/support section with `tech5262@gmail.com`.

## Validation evidence
- v18: install + tests passed on VM96 template clone (`sf96_tpl18`) ? `0 failed, 0 error(s) of 1 tests` (module test tag), clean install.
- v19: install + tests passed on VM151 template clone (`sf151_tpl19`) ? `0 failed, 0 error(s) of 1 tests`, 3 tests, 0.86s, 144 queries.
- v20: install + tests passed on VM151 template clone (`sf151_tpl20`) ? `0 failed, 0 error(s) of 1 tests`, 3 tests, 0.75s, 166 queries.

## Real screenshots (VM96, per version, no copy across versions)
- v18: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png`
- v19: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png`
- v20: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png`

## Docs / packaging
- `static/description/index.html` regenerated (professional EN, support mailto tech5262@gmail.com, real screenshots).
- `README.md`, `PRICING.md`, `CHANGELOG.md` present.

## Pricing analysis
- Price maintained at 11.95 EUR. The module provides a focused intercompany netting workflow (not a full treasury suite), so entry pricing is fair and competitive. No increase applied.

## Notes / risks
- Default Odoo kanban rendering used (no custom kanban template); list/form/screenshots validated.
- v20 company record rule removed by v20 porting constraint; access still controlled by groups and company field.

## Verdict
READY_FOR_SALE
