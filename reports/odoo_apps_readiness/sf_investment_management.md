# SF Investment Management & Portfolios ? Readiness Report

- Module: `sf_investment_management`
- Name: Investment Management & Portfolios
- Version: 18.0.1.0 / 19.0.1.0 / 20.0.1.0
- Category: Finance
- License: OPL-1
- Author/Website: preserved as declared in manifest
- Price: 11.95 EUR (maintained)

## Scope delivered
- Investment portfolios and investment lines (stocks/bonds/etc.).
- Valuations, incomes/dividends/coupons, maturity alerts/cron.
- Portfolio workflow and reports.
- Professional index/support section with `tech5262@gmail.com`.

## Validation evidence
- v18: install + tests passed on VM96 template clone (`sf96_tpl18`) ? 0 failed, 0 error(s) of 8 tests.
- v19: install + tests passed on VM151 template clone (`sf151_tpl19`) ? 0 failed, 0 error(s) of 8 tests (10 tests, 2.35s, 895 queries).
- v20: install + tests passed on VM151 template clone (`sf151_tpl20`) ? 0 failed, 0 error(s) of 8 tests (10 tests, 2.67s, 843 queries).

## Real screenshots (VM96, per version, no copy across versions)
- v18/v19/v20: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png`

## Docs / packaging
- `static/description/index.html` regenerated (professional EN, support mailto tech5262@gmail.com, real screenshots).
- `README.md` present.

## Fixes applied
- Removed junk security group.
- Converted create() methods to `model_create_multi` with safe sequence fallback.
- Fixed tests for `groups_id`/`group_ids` compatibility and guarded multi-company rule test for v20 rule-removal constraint.
- Made report existence test robust across versions/ports.

## Pricing analysis
- Price maintained at 11.95 EUR (portfolio tracking scope; no unjustified increase).

## Verdict
READY_FOR_SALE
