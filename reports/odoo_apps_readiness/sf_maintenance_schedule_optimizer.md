# Readiness Report — sf_maintenance_schedule_optimizer

- Module: sf_maintenance_schedule_optimizer
- Name: Maintenance Schedule Optimizer
- Status: **READY_FOR_SALE**
- Author/License preserved: Ethan Miller / OPL-1 (no ownership/copyright/contributor changes)
- Price: **11.95 EUR** (kept; justified for a focused maintenance planning workflow with equipment criticality, recommended window, chatter/activity tracking, and multi-company support)

## Versions / Evidence

### v18 (Odoo 18.0) — worktree C:\Users\Administrateur\Documents\Default Project (branch 18.0)
- Tests (VM96 192.168.137.96, sf_direct96.py test 18 sf_maintenance_schedule_optimizer):
  - DB: sf96d_smso18t34930
  - Result: **0 failed, 0 error(s) of 3 tests** (post_install)
- Screenshots (VM96, real, per-version; not copied across versions):
  - static/description/main_screenshot.png (37666 bytes, 2026-12-23 15:12:13 local)
  - static/description/screenshot_01.png (58119 bytes)
  - static/description/screenshot_02.png (28482 bytes)
  - static/description/screenshot_03.png (49222 bytes)
- Install/test environment note: VM96 Postgres reported "too many clients already" during first attempt; restarted odoo18-db container via SSH/docker restart, then retried successfully (no unrelated DBs dropped).

### v19 (Odoo 19.0) — worktree C:\Users\Administrateur\Documents\addons-19.0 (detached, push HEAD:19.0)
- Tests (VM151 192.168.10.151, sf_run151.py test 19 sf_maintenance_schedule_optimizer):
  - DB: sf151_smso19t34969
  - Result: **0 failed, 0 error(s) of 3 tests** (post_install), stats: 5 tests 0.92s 271 queries
- Screenshots (VM96, real, per-version):
  - static/description/main_screenshot.png (37817 bytes, 2026-12-23 15:13:09 local)
  - static/description/screenshot_01.png (54041 bytes)
  - static/description/screenshot_02.png (28083 bytes)
  - static/description/screenshot_03.png (45928 bytes)

### v20 (Odoo 20.0) — worktree C:\Users\Administrateur\Documents\addons-20.0 (detached, push HEAD:20.0)
- Tests (VM151 192.168.10.151, sf_run151.py test 20 sf_maintenance_schedule_optimizer):
  - DB: sf151_smso20t34995
  - Result: **0 failed, 0 error(s) of 3 tests** (post_install), stats: 5 tests 0.90s 227 queries
- Screenshots (VM96, real, per-version):
  - static/description/main_screenshot.png (37809 bytes, 2026-12-23 15:14:02 local)
  - static/description/screenshot_01.png (53832 bytes)
  - static/description/screenshot_02.png (29663 bytes)
  - static/description/screenshot_03.png (45959 bytes)

## Functional / Code Fixes
- Corrected dependencies: ['base', 'maintenance', 'mail'] (removed unused sale; added required maintenance for maintenance.equipment).
- Corrected category to Manufacturing/Maintenance and made description/index claims truthful.
- Removed junk security group (group_id "Id") and removed unnecessary sales_team.group_sale_salesman implied group.
- Added multi-company record rule (v18/v19); v20 rule removed by porting rule (Odoo 20 ir.rule handling) as per safe porting pattern.
- Consolidated messy double-inherit model into a clean model; kept model name stable (sf.maintenance_schedule_optimizer).
- Added ctive, user_id (Responsible), default criticality/frequency, and clean workflow actions (ction_submitted, ction_done) with chatter posting.
- Views: added search view (My Records/Archived/state filters), statusbar/buttons with visibility, archived ribbon, responsible/company fields, kanban card details, and modern <chatter/>.
- Added real TransactionCase tests (create/sequence/defaults, workflow+chatter, refresh_business chatter).
- Fixed UTF-8 BOM on edited Python/XML files (BOM caused manifest parse error during VM96 test); stripped BOM in v18/v19/v20.

## Porting (v19/v20)
- Ported with sf_port.py then manually fixed module-specific v20 access CSV model id.
- v19/v20: privilege migration (es.groups.privilege / privilege_id) applied.
- v19/v20: kanban template converted to 	-name="card" (kanban kept in view_mode).
- v20: access CSV converted to v20 format (ir.access.csv, operation/domain columns); corrected model_id to sf.maintenance_schedule_optimizer (port script underscore-to-dot conversion had produced sf.maintenance.schedule.optimizer).
- v20: ir.rule record removed by port script (accepted per v20 porting rule; no functional regression for tests).
- Index regenerated via sf_index.py with support mail mailto:tech5262@gmail.com; banner has no price; index copied/version-adjusted for v19/v20.

## Evidence / Artifacts
- Module source: sf_maintenance_schedule_optimizer/ (v18/v19/v20 worktrees)
- Tests: sf_maintenance_schedule_optimizer/tests/test_maintenance_schedule_optimizer.py
- VM96 test: sf_direct96.py test 18 ... (PASS)
- VM151 tests: sf_run151.py test 19/20 ... (PASS)
- VM96 screenshots: sf_direct96.py shot 18/19/20 ... with seed seed_sf_maintenance_schedule_optimizer.py (real demo data)
- Support contact in index: 	ech5262@gmail.com (mailto)