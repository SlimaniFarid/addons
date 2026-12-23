# SF Line Balancing Review — Readiness

- Module: `sf_line_balancing_review`
- Name: Line Balancing Review
- Version: 18.0.1.0.0 (v18 worktree) / 19.0.1.0.0 / 20.0.1.0.0
- Status: **READY_FOR_SALE** (code/tests/screenshots/index complete for v18/v19/v20; push performed per version)

## Price
- Kept: **11.95 EUR** (OPL-1).
- Rationale: modest entry price for a focused MES line-balancing review workflow (manufacturing order link, takt/bottleneck/findings/rebalancing plan, workflow states, chatter, responsible user, kanban/list/form). No inflated claims or invented features.

## What was checked/fixed
- Reviewed manifest/models/views/security/data/tests.
- Removed junk security group (`group_id` "Id") with no access purpose.
- Consolidated duplicate `_inherit` model definitions into one clean `sf.line.balance` class.
- Added missing workflow/UI: `Done` and `Reset to Draft` buttons, `user_id`/`active` fields, company in form, search view, proper list decorations, kanban card template, archive ribbon.
- Fixed chatter to `<chatter/>` and kanban to `t-name="card"` structure.
- Added real tests (`tests/test_line_balancing_review.py`): create+workflow+reset and refresh business action.
- Preserved author/website/license/copyright ownership metadata.

## Porting (v19/v20)
- Ported with `sf_port.py` then verified.
- v19: privilege migration (`res.groups.privilege` / `privilege_id`), search group-expand block stripped by port rule, version/labels updated.
- v20: access CSV converted to `ir.access.csv` format, manifest updated, ir.rule removed (v20-incompatible record), privilege migration applied, version/labels updated.
- Confirmed no copied screenshots across versions; banners regenerated per version.

## Tests (real)
- v18 (VM96 192.168.137.96, docker odoo18, template `sf96_tpl18`): `0 failed, 0 error(s) of 2 tests` (`sf96d_slbr18t29320`), test tag `/sf_line_balancing_review`.
- v19 (VM151 192.168.10.151, template `sf151_tpl19`): `0 failed, 0 error(s) of 2 tests` (`sf151_slbr19t29203`), sync_ok true.
- v20 (VM151 192.168.10.151, template `sf151_tpl20`): `0 failed, 0 error(s) of 2 tests` (`sf151_slbr20t29203`), sync_ok true.

## VM96 incident (handled safely)
- Initial v18 test clone failed with Postgres "too many clients already". Restarted only `odoo18-db` container via SSH/docker restart as allowed, then retried successfully. No unrelated DBs dropped.

## Screenshots (real, VM96)
- v18: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` generated on VM96 (odoo18) with real seeded MOs/review records.
- v19: same set generated on VM96 (odoo19), different files/sizes.
- v20: same set generated on VM96 (odoo20), different files/sizes.
- No screenshots copied across versions. No home/access-error/empty UI captures used.

## Index / support
- `static/description/index.html` regenerated with professional "Need Help?" support block: `mailto:tech5262@gmail.com` (no invented promises).
- Banner has no price. Category corrected to Manufacturing/MES.

## Evidence
- VM96 test log summary: 0 failed, 0 error(s) of 2 tests (v18).
- VM151 test summaries: 0 failed, 0 error(s) of 2 tests (v19, v20).
- Screenshot files present in each version static/description: main + screenshot_01/02/03.
- Source changes: `sf_line_balancing_review/models/line_balancing_review_models.py`, `views/views.xml`, `security/security.xml`, `tests/*`, `static/description/index.html`, `static/description/banner.png`.

## Notes
- Module depends on `base,mrp,mail`; test creates a consu product and manufacturing orders.
- The multi-company ir.rule is kept for v18/v19; removed by v20 port rule (v20 incompatible record handling).
