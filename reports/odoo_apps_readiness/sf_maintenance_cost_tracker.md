# sf_maintenance_cost_tracker ? Readiness (READY_FOR_SALE)

## Summary
- Module: `sf_maintenance_cost_tracker` (Maintenance Cost Tracker)
- Category: Maintenance
- Version targets: 18.0.1.0.0 / 19.0.1.0.0 / 20.0.1.0.0
- Price: **11.95 EUR** (OPL-1). Kept (small, focused maintenance cost tracking add-on: equipment/period costs, automatic total, workflow, chatter/activities). No frozen-price constraint indicated; price is reasonable for scope.
- License/author preserved: OPL-1 / Ethan Miller.

## Real tests (executed)
- v18 (VM96 192.168.137.96, docker odoo18/odoo18-db, template sf96_tpl18): `sf_direct96.py test 18 sf_maintenance_cost_tracker` ? **PASS** (0 failed, 0 error(s) of 3 tests). DB: `sf96d_smct18t32811`.
- v19 (VM151 192.168.10.151, template sf151_tpl19): `sf_run151.py test 19 sf_maintenance_cost_tracker` ? **PASS** (0 failed, 0 error(s) of 3 tests). DB: `sf151_smct19t32829`.
- v20 (VM151 192.168.10.151, template sf151_tpl20): `sf_run151.py test 20 sf_maintenance_cost_tracker` ? **PASS** (0 failed, 0 error(s) of 3 tests). DB: `sf151_smct20t32853`.

## Real screenshots (VM96, per version, not copied across versions)
Taken with `sf_direct96.py shot` on VM96 using a real demo seed (creates maintenance equipment + submitted cost record + draft extra record). Files present and non-empty in each version's `static/description/`:
- `main_screenshot.png` (list)
- `screenshot_01.png` (form, submitted record)
- `screenshot_02.png` (kanban)
- `screenshot_03.png` (extra form record, draft / REC2)

## Fixes / changes
- Fixed dependency bug: replaced incorrect `sale` dependency with `maintenance` (model uses `maintenance.equipment`); removed junk sales-team implied group.
- Removed junk security group (`group_id` "Id").
- Cleaned model: consolidated duplicated class definitions, added computed stored `total_cost = preventive + corrective + parts`, kept workflow (`draft -> submitted -> done`) and chatter status posting.
- Updated views: modern `<chatter/>`, submit/done buttons with visibility, company/responsible/total fields, search filters (My Records, status, archived), kanban details.
- Replaced misleading manifest/index claims (removed unimplemented "smart filters/overdue detection" marketing claims) with honest feature text.
- Added real tests (`tests/test_maintenance_cost_tracker.py`): sequence + total computation + workflow, chatter refresh, responsible/company defaults.
- Regenerated index with professional support block (`mailto:tech5262@gmail.com`), no price on banner; kept price/author/license intact.

## v19/v20 porting notes
- Ported with `sf_port.py` then verified/fixed.
- v19/v20: `res.groups.privilege` / `privilege_id` migration applied in security; privilege name XML-safe.
- v19/v20: kanban template converted to `t-name="card"` (kanban kept in view_mode).
- v19/v20: search `<group expand=...>` Group By block stripped by port script (filters retained); XML validated.
- v20: access CSV converted to `ir.access.csv` format and manifest updated (`model_sf_maintenance_cost_tracker -> sf.maintenance_cost_tracker`).
- v20: no ir.rule records to remove.
- Tests copied and pass on v19/v20.

## Evidence
- Tests: VM96 v18 PASS + VM151 v19/v20 PASS (commands above, 0 failed / 0 errors).
- Screenshots: 4 real PNGs per version in `static/description/` (VM96), distinct per version.
- No fabricated features/screenshots; no secrets committed; no unrelated files committed.

## Status
READY_FOR_SALE
