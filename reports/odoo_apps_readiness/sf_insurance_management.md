# SF Insurance & Claims Management ? Readiness Report

- Module: `sf_insurance_management`
- Name: Insurance & Claims Management
- Version: 18.0.1.0 / 19.0.1.0 / 20.0.1.0
- Category: Operations
- License: OPL-1
- Author/Website: preserved as declared in manifest
- Price: 11.95 EUR (maintained; focused insurance/claims workflow for SMEs)

## Scope delivered
- Insurers, policies, guarantees, and claims management.
- Policy lifecycle (draft/active/under review/expired/cancelled) and claim workflow (declare/review/estimate/settle/reject).
- Renewal/reminder cron logic and activity scheduling.
- Reports/dashboard views and configuration settings.
- Professional index/support section with `tech5262@gmail.com`.

## Validation evidence
- v18: install + tests passed on VM96 template clone (`sf96_tpl18`) ? `0 failed, 0 error(s) of 11 tests`.
- v19: install + tests passed on VM151 template clone (`sf151_tpl19`) ? `0 failed, 0 error(s) of 11 tests`, 13 tests, 2.47s, 1017 queries.
- v20: install + tests passed on VM151 template clone (`sf151_tpl20`) ? `0 failed, 0 error(s) of 11 tests`, 13 tests, 3.06s, 1042 queries.

## Real screenshots (VM96, per version, no copy across versions)
- v18: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` (policy list/form/kanban/form)
- v19: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png`
- v20: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png`

## Docs / packaging
- `static/description/index.html` regenerated (professional EN, support mailto tech5262@gmail.com, real screenshots).
- `README.md` present.

## Fixes applied
- Removed junk security group.
- Fixed undefined `UserWarning` in settlement path (use `UserError`).
- Made create() methods `model_create_multi`-compatible.
- Made tests compatible with v19/v20 user group field (`groups_id`/`group_ids`).
- Guarded multi-company rule test for v20 rule-removal constraint.
- v19/v20 port applied (access/rule/report compatibility per pipeline).

## Pricing analysis
- Price maintained at 11.95 EUR. Scope is practical but not a full enterprise insurance suite; entry price is appropriate.

## Notes / risks
- v20 company record rules removed by v20 porting constraint; group/company fields remain in model and UI.
- Screenshots focus on policy workflow (core object) with seeded guarantees/claims data.

## Verdict
READY_FOR_SALE
