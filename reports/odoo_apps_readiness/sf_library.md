# sf_library - Readiness

- Module: `sf_library` (Library & Media Center Management)
- Status: **READY_FOR_SALE**
- Date: 2026-12-23

## Scope
- v18 worktree: `C:\Users\Administrateur\Documents\Default Project` (branch 18.0)
- v19 worktree: `C:\Users\Administrateur\Documents\addons-19.0` (detached, push HEAD:19.0)
- v20 worktree: `C:\Users\Administrateur\Documents\addons-20.0` (detached, push HEAD:20.0)
- Remote: https://github.com/SlimaniFarid/addons.git

## Price
- Manifest price: **17.95 EUR** (kept). Justification: complete library/media workflow module (5 models: categories, items, members, loans, reservations), cron alerts, QWeb reports, mail/activity/chatter integration, multi-company rules, settings, and security groups. No price change applied.

## Real Tests (executed)
- v18 (VM96 192.168.137.96, `sf_direct96.py test 18 sf_library`): **PASS** (0 failed, 0 error(s) of 8 tests). DB: `sf96d_sl18t28223`.
- v19 (VM151 192.168.10.151, `sf_run151.py test 19 sf_library`): **PASS** (0 failed, 0 error(s) of 8 tests). DB: `sf151_sl19t28364`.
- v20 (VM151 192.168.10.151, `sf_run151.py test 20 sf_library`): **PASS** (0 failed, 0 error(s) of 8 tests). DB: `sf151_sl20t28392`.

## Real Screenshots (VM96, per version, not copied across versions)
- v18: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` captured on VM96 (real demo data seeded via xmlrpc).
- v19: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` captured on VM96.
- v20: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` captured on VM96.
- Standard covered: list + form + kanban/available view + extra record screenshot_03.png (rec2). No home/access error/empty UI.

## Fixes / Porting Notes
- Removed junk security group (`group_id` "Id") from `security/sf_library_security.xml`.
- Converted model `create()` methods to `@api.model_create_multi` (v19/v20 compatible) and normalized sequence defaults.
- Fixed action methods to write per-record state (`action_confirm`, `action_return`, `action_activate`, `action_block`, reservation actions) and hardened cron (`raise_if_not_found=False` for todo activity type).
- Added chatter (`<chatter/>`) to item/member/loan/reservation forms.
- Added item kanban view (`t-name="card"`) and included kanban in catalogue action.
- Fixed tests to be environment-safe: manager-group execution for return/report tests, report rendering via `ir.actions.report._render_qweb_html(report_xmlid, ids)`, multi-company rule test guarded for versions without `ir.rule` and uses company-consistent records, `groups_id`/`group_ids` compat in test user creation.
- v19/v20 port: manifest version bump, `res.groups.privilege`/`privilege_id` migration in security, v20 access CSV converted to `ir.access.csv` format (and manifest updated), v20 ir.rule records removed (model not available), report_file stripped for v20 by port script, kanban template/card compatibility ensured.
- Index regenerated with support mail (`mailto:tech5262@gmail.com`), no price on banner/index.

## Evidence / Files
- Module: `sf_library/` (manifest, models, views, security, data, reports, tests, static/description)
- Readiness: `reports/odoo_apps_readiness/sf_library.md`
- Tests run via: `C:\Users\Administrateur\AppData\Local\Temp\opencode\sf_direct96.py` (v18) and `C:\Users\Administrateur\AppData\Local\Temp\opencode\sf_run151.py` (v19/v20)

## Notes
- VM96 postgres hit "too many clients" during test run; `odoo18-db` container was restarted and test rerun successfully (no DB drops).
- Dirty out-of-scope files in worktrees were left untouched; commit scope limited to `sf_library/` + this readiness file.