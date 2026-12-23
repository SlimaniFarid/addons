# sf_maintenance_intake - Readiness (READY_FOR_SALE)

## Summary
- Module: `sf_maintenance_intake` (Maintenance Request Intake)
- Category: Manufacturing/Maintenance
- Version targets: 18.0.1.0.0 / 19.0.1.0.0 / 20.0.1.0.0
- Price: **11.95 EUR** (OPL-1). Kept (focused maintenance intake/triage workflow with equipment link, priority, assignment, resolution, chatter/activities). No frozen-price constraint indicated; price is reasonable for scope.
- License/author preserved: OPL-1 / Ethan Miller. No ownership/contributor/history rewrite.

## Real tests (executed)
- v18 (VM96 192.168.137.96, docker odoo18/odoo18-db, template sf96_tpl18): `sf_direct96.py test 18 sf_maintenance_intake` -> **PASS** (0 failed, 0 error(s) of 3 tests). DB: `sf96d_smi18t33860`.
- v19 (VM151 192.168.10.151, template sf151_tpl19): `sf_run151.py test 19 sf_maintenance_intake` -> **PASS** (0 failed, 0 error(s) of 3 tests). DB: `sf151_smi19t33945`.
- v20 (VM151 192.168.10.151, template sf151_tpl20): `sf_run151.py test 20 sf_maintenance_intake` -> **PASS** (0 failed, 0 error(s) of 3 tests). DB: `sf151_smi20t33970`.

## Real screenshots (VM96, per version, not copied across versions)
Taken with `sf_direct96.py shot` on VM96 using a real demo seed (creates maintenance equipment + in-progress intake record + extra submitted record). Files present and non-empty in each version's `static/description/`:
- `main_screenshot.png` (list)
- `screenshot_01.png` (form, in-progress record)
- `screenshot_02.png` (kanban)
- `screenshot_03.png` (extra form record / REC2)

## Fixes / changes
- Fixed broken view/form flow: added Resolve action button with proper state visibility, added `company_id`/`user_id` fields, and corrected list badge decorations to match real states (`submitted/triaged/in_progress/resolved`).
- Replaced legacy chatter `<div class="oe_chatter">...</div>` with `<chatter/>` and added a real search view (My Records, status filters, Archived).
- Cleaned model: kept minimal safe workflow (`submitted -> triaged -> in_progress -> resolved`), preserved `@api.model_create_multi` sequence creation, added tracking/defaults for requester/equipment/priority.
- Removed misleading marketing claims (overdue detection / unimplemented "to-do" smart filter claims) and replaced with honest feature text.
- Added real tests (`tests/test_maintenance_intake.py`): sequence/defaults, workflow + resolution note, chatter refresh action.
- Updated index with professional "Need Help?" support block (`mailto:tech5262@gmail.com`), no price on banner. Regenerated banners per version.

## v19/v20 porting notes
- Ported with `sf_port.py` then verified.
- v19/v20: `res.groups.privilege` / `privilege_id` migration applied in security (local category retained).
- v19/v20: kanban template converted to `t-name="card"` (kanban kept in view_mode).
- v19: `ir.rule` retained (company multi-company rule); access CSV kept in v18 format.
- v20: `ir.rule` removed by port script; access CSV converted to `ir.access.csv` format and manifest updated.
- v19/v20 manifests/index versions updated; banners regenerated per version.
- Tests copied and pass on v19/v20.

## Evidence
- Tests: VM96 v18 PASS + VM151 v19/v20 PASS (commands above, 0 failed / 0 errors).
- Screenshots: 4 real PNGs per version in `static/description/` (VM96), distinct per version.
- No fabricated features/screenshots; no secrets committed; no unrelated files committed.

## Status
READY_FOR_SALE
