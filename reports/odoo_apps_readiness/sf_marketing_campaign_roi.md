# sf_marketing_campaign_roi

- Status: **READY_FOR_SALE**
- Module: `sf_marketing_campaign_roi` (Marketing Campaign ROI Tracker)
- Versions validated: 18.0 / 19.0 / 20.0
- Price: **11.95 EUR** (kept; justified for a small but complete campaign ROI tracking app with workflow, chatter, computed ROI, filters/kanban, and tests)
- License: OPL-1 (preserved)
- Author/website: preserved (`Ethan Miller`, website unchanged)
- Protected manifest fields preserved: name/author/website/license/category/summary/description/images/price/currency

## What was checked/fixed
- Reviewed manifest/models/views/security/data/tests across v18/v19/v20.
- Kept module small and safe: no invented features, no unrelated refactors.
- v18 source: clean model (`sf.marketing_campaign_roi`) with sequence, responsible user, campaign/channel/spend/revenue/leads/conversions, computed `roi_percent = ((revenue-spend)/spend)*100` (zero-spend safe), workflow (`draft -> submitted -> done`), chatter/activity mixins, refresh action, search filters (My Records / To Do / Done / group by status-channel-responsible), list/form/kanban views.
- Security: module category + user/manager groups; access CSV grants user CRUD (no unlink) and manager full CRUD. Removed junk/non-essential implied group from earlier draft; no incompatible record rule kept.
- v19/v20 porting: manifest version bumped (19.0.1.0.0 / 20.0.1.0.0), security migrated to `res.groups.privilege` + `privilege_id` (v19/v20), v20 access migrated to `ir.access.csv` (v20 operation/domain format), kanban template uses `t-name="card"` for v19/v20, chatter uses `<chatter/>`, view modes kept as `list,form,kanban`. XML escaping/syntax verified.
- Index/support: professional `index.html` with real screenshots and "Need Help?" support block linking to `mailto:tech5262@gmail.com` (no invented promises). Banner has no price. Icon/banner/index/screenshots present per version.

## Tests (real, executed)
- **v18 (VM96, 192.168.137.96, docker odoo18/odoo18-db, template sf96_tpl18):** `py -3 sf_direct96.py test 18 sf_marketing_campaign_roi` -> `0 failed, 0 error(s) of 3 tests` (post_install). DB cloned from template, module installed with `--test-enable --test-tags /sf_marketing_campaign_roi`, test DB dropped after run.
- **v19 (VM151, 192.168.10.151, template sf151_tpl19):** `py -3 sf_run151.py test 19 sf_marketing_campaign_roi` -> `0 failed, 0 error(s) of 3 tests` (post_install, 5 tests 0.25s). Synced to `/opt/odoo/19/extra-addons`, tests confirmed present, test DB dropped.
- **v20 (VM151, 192.168.10.151, template sf151_tpl20):** `py -3 sf_run151.py test 20 sf_marketing_campaign_roi` -> `0 failed, 0 error(s) of 3 tests` (post_install, 5 tests 0.28s). Synced to `/opt/odoo/20/extra-addons`, tests confirmed present, test DB dropped.

VM96 note: initial v18 test hit postgres "too many clients"; recovered by restarting `odoo18-db` container via SSH/docker restart, then re-ran successfully (no unrelated DBs dropped).

## Screenshots (real, per version, VM96)
Captured on VM96 using `sf_direct96.py shot` with a real seeded campaign dataset (2 records: one done email campaign with ROI, one submitted social campaign) via xmlrpc seed. Screenshots are version-specific (separate DB/port/container per version), not copied across versions.

- v18: `main_screenshot.png` (32695 B), `screenshot_01.png` (56980 B, form), `screenshot_02.png` (27891 B, kanban), `screenshot_03.png` (54388 B, extra form record)
- v19: `main_screenshot.png` (32305 B), `screenshot_01.png` (53294 B, form), `screenshot_02.png` (27843 B, kanban), `screenshot_03.png` (50300 B, extra form record)
- v20: `main_screenshot.png` (33884 B), `screenshot_01.png` (52198 B, form), `screenshot_02.png` (29147 B, kanban), `screenshot_03.png` (49917 B, extra form record)

## Evidence / artifacts
- Module code: `sf_marketing_campaign_roi/` (manifest, models, views, security, data, tests, static/description)
- Tests: `sf_marketing_campaign_roi/tests/test_campaign_roi.py` (create+sequence+ROI compute, workflow+chatter, zero-spend guard)
- Screenshots: `sf_marketing_campaign_roi/static/description/main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` (per version worktree)
- Index: `sf_marketing_campaign_roi/static/description/index.html` (support mail `tech5262@gmail.com`, no price on banner)

## Residual risk / notes
- No external demo video.
- No UI click-through recorded beyond real screenshots + functional tests; module is simple CRUD/workflow with computed ROI.
- Multi-company record rule not included (kept simple/safe; company field exists and is tracked).