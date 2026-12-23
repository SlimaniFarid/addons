# sf_lead_scoring_ai readiness

- Module: `sf_lead_scoring_ai`
- Name: Lead Scoring Engine
- Version: 18.0.1.0.0 / 19.0.1.0.0 / 20.0.1.0.0 (author/website/license/price preserved)
- Date: 2026-12-23
- Price: 17.95 EUR (unchanged; not a frozen-price module; no increase/decrease justified)

## Scope
- Fixed module `sf_lead_scoring_ai` end-to-end for Odoo 18/19/20.
- Prior batch status: `installed_with_issues` (`test_fail_or_warn_rc`) on v18 batch run.

## Root causes fixed
- Broken scaffold code: `scoring_rule.py` referenced missing `state` field and had unusable workflow methods; `lead_score.py` contained broken booster inheritance calling non-existent `super().action_confirm()` and a duplicate `_RefreshBusiness` pattern.
- Broken/meaningless tests: `test_workflow` asserted `state` existed (missing), `test_company_isolation` relied on non-existent record rules and invalid user setup, and create tests omitted required broken fields.
- Wrong dependencies: manifest depended on `account, stock` (unused) and missed `crm` while model used `crm.lead`.
- Data/quality issues: duplicate access CSV rows, junk security group (`group_id`), duplicate `name` field in scoring rule form, no lead score kanban view despite action declaring kanban, nonsensical required Boolean `field_name`, `score_value` as Char, `scored_date` default using datetime method for a Date field, and string `'True'` default for active.
- File encoding issue during fix: PowerShell-authored BOMs were stripped from source/XML/CSV/MD/HTML files before final tests.

## Functional fixes applied (v18 source)
- Rebuilt `sf.lead.scoring.ai.lead.score` as a coherent model: sequence reference (`LS-`), lead link, score/grade/date, responsible user, workflow (`draft/scored/qualified/disqualified`), chatter, and refresh action.
- Rebuilt `sf.lead.scoring.ai.scoring.rule` as a coherent model: sequence (`SR-`), field/operator/score/sequence/active, workflow (`draft/confirmed/cancelled`), chatter.
- Added lead score sequence record and kept scoring rule sequence.
- Cleaned security: removed junk group, kept user/manager groups, added company record rules (v18/v19).
- Cleaned access CSV duplicates.
- Fixed views: statusbars/buttons, kanban for lead scores (`t-name="card"`), list/form cleanup, no duplicate name field.
- Updated manifest/README/index to reflect real dependencies (`crm`, `mail`) and real functionality. No price on banner/index.

## v19/v20 porting
- Ported from fixed v18 source using `sf_port.py` to v19/v20.
- v19: added `res.groups.privilege` and switched groups to `privilege_id` (kept company record rules). Manifest version `19.0.1.0.0`.
- v20: added `res.groups.privilege` and switched groups to `privilege_id`; converted access control to v20 `ir.access.csv` format (`operation`/domain) and updated manifest data reference; removed incompatible ir.rules per v20 convention used in this repo. Manifest version `20.0.1.0.0`.
- Confirmed no legacy chatter div; kanban uses `t-name="card"`.

## Tests (real)
- v18 (VM96 192.168.137.96, docker `odoo18` / `odoo18-db`, cloned from `sf96_tpl18`): PASS
  - `sf_direct96.py test 18 sf_lead_scoring_ai`
  - Result: `0 failed, 0 error(s) of 3 tests`
- v19 (VM151 192.168.10.151, CLI, template `sf151_tpl19`): PASS
  - `sf_run151.py test 19 sf_lead_scoring_ai`
  - Result: `0 failed, 0 error(s) of 3 tests` (stats: 5 tests, 0.32s, 100 queries)
- v20 (VM151 192.168.10.151, CLI, template `sf151_tpl20`): PASS
  - `sf_run151.py test 20 sf_lead_scoring_ai`
  - Result: `0 failed, 0 error(s) of 3 tests` (stats: 5 tests, 0.34s, 95 queries)

## Screenshot evidence (real, VM96 192.168.137.96)
- v18 (`sf_direct96.py shot 18 ...`): `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` captured (non-empty).
- v19 (`sf_direct96.py shot 19 ...`): `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` captured (non-empty).
- v20 (`sf_direct96.py shot 20 ...`): `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` captured (non-empty).
- Screenshots were taken per version on VM96 (not copied across versions). Seed created CRM leads/rules/scores via XML-RPC.

## Evidence files
- `static/description/banner.png` (no price)
- `static/description/icon.png`
- `static/description/index.html` (support mailto:tech5262@gmail.com, no price)
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png`

## Notes
- VM96 postgres hit "too many clients already" during an initial test/shot attempt; recovered by restarting `odoo18-db` container as allowed, then retried successfully. No unrelated DBs dropped.
- No secrets committed.