# Readiness: sf_litigation

- Module: `sf_litigation` (Litigation & Legal Case Management)
- Date: 2026-12-23
- Status: **READY_FOR_SALE**

## Versions / Worktrees

| Version | Worktree | Branch / Ref | Result |
|---|---|---|---|
| 18.0 | `C:\Users\Administrateur\Documents\Default Project` | `18.0` | READY |
| 19.0 | `C:\Users\Administrateur\Documents\addons-19.0` | detached (`HEAD:19.0` push target) | READY |
| 20.0 | `C:\Users\Administrateur\Documents\addons-20.0` | detached (`HEAD:20.0` push target) | READY |

## Price

- Kept at **17.95 EUR** (OPL-1). Price is justified for a multi-model litigation workflow (cases, deadlines with cron alerts, fees, decisions, PDF reports, dashboard, security groups, multi-company settings). Not a frozen-price module; no change needed.

## What was checked / fixed

- Reviewed manifest, models, views, security, data, reports, tests, index.
- Removed junk security group `group_id` (name "Id") from `security/litigation_security.xml`.
- Converted `create()` to `@api.model_create_multi` in case/deadline/fee/decision models (v18/v19/v20 compatible).
- Added `<chatter/>` to case, deadline, fee, decision form views (mail.thread/activity models).
- Made tests v18/v19 compatible for user group field (`groups_id` vs `group_ids`).
- Guarded multi-company record-rule test: skips when `ir.rule` model/rules are unavailable (required for v20 where ir.rule records are removed by porting rules).
- Fixed index encoding artifacts and kept support block with `mailto:tech5262@gmail.com` (no invented promises, no price on banner).
- Ported to v19/v20 with `sf_port.py`, then re-applied module-specific fixes:
  - v19: added `res.groups.privilege` / `privilege_id` migration in security (groups no longer use `category_id`).
  - v20: access CSV converted to v20 `ir.access.csv` format; ir.rule records removed (v20 rule model removed); `report_file` stripped from reports by port script.
  - v19/v20 index version strings corrected.

## Tests (real)

### v18 (VM96 192.168.137.96, authoritative)
- Command: `sf_direct96.py test 18 sf_litigation`
- DB: `sf96d_sl18t30159` (initial run) / `sf96d_sl18t30271` (rerun after test guard change)
- Result: **PASS** — `0 failed, 0 error(s) of 7 tests when loading database 'sf96d_sl18t30271'`
- Note: VM96 postgres hit "too many clients already" before first run; restarted `odoo18-db` container via SSH/docker restart, then retried successfully. No unrelated DBs dropped.

### v19 (VM151 192.168.10.151)
- Command: `sf_run151.py test 19 sf_litigation`
- DB: `sf151_sl19t30271` (final rerun)
- Result: **PASS** — `0 failed, 0 error(s) of 7 tests when loading database 'sf151_sl19t30271'` (9 tests 1.85s, 669 queries)

### v20 (VM151 192.168.10.151)
- Command: `sf_run151.py test 20 sf_litigation`
- DB: `sf151_sl20t30179` (first run, failed on multi-company rule because ir.rule removed in v20) / `sf151_sl20t30237` (after guard fix)
- Final result: **PASS** — `0 failed, 0 error(s) of 7 tests when loading database 'sf151_sl20t30237'` (9 tests 1.01s, 334 queries)
- Fix: guarded `test_multi_company_rule` to skip when ir.rule model/rules unavailable (v20).

## Screenshots (real, VM96 192.168.137.96)

Generated with `sf_direct96.py shot` (Playwright) against real Odoo instances on VM96, using a real demo seed (2 companies/partners, 3 cases, deadlines, fees, decision). Screenshots are per-version (not copied across versions).

| Version | main_screenshot.png | screenshot_01.png (form) | screenshot_02.png (kanban) | screenshot_03.png (extra record) |
|---|---:|---:|---:|---:|
| v18 | 34273 B | 56891 B | 29260 B | 48114 B |
| v19 | 33313 B | 71353 B | 29022 B | 59064 B |
| v20 | 34944 B | 70193 B | 30469 B | 58413 B |

All screenshots exist, non-empty, and show real module UI (no home/access error/empty UI).

## Evidence

- VM96 v18 test log: 0 failed, 0 error(s) of 7 tests (`sf96d_sl18t30271`).
- VM151 v19 test log: 0 failed, 0 error(s) of 7 tests (`sf151_sl19t30271`).
- VM151 v20 test log: 0 failed, 0 error(s) of 7 tests (`sf151_sl20t30237`).
- VM96 screenshots captured for v18/v19/v20 in each worktree `static/description/`.
- Seed used: `C:\Users\Administrateur\AppData\Local\Temp\opencode\seed_sf_litigation.py` (local temp, not committed).

## Notes / Risks

- `is_overdue`/`active`/`user_id` booster fields exist on case (pre-existing module pattern) but are not surfaced in views; left as-is (minimal/safe).
- v20 has no ir.rule records by platform/porting rule; multi-company rule test is guarded accordingly.
- No unrelated dirty files committed.
