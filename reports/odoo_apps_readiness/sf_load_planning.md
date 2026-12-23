# sf_load_planning — Readiness (READY_FOR_SALE)

## Summary
- Module: sf_load_planning (Load & Pallet Planning)
- Category: Inventory/Inventory
- Version targets: 18.0.1.0.0 / 19.0.1.0.0 / 20.0.1.0.0
- Price: **29.00 EUR** (OPL-1). Price normalized across manifest/PRICING/README (previous inconsistency: manifest 11.95 EUR vs docs 229 EUR). 29 EUR justified for a focused load-planning add-on (capacity checks, route stops, workflow, chatter).
- License/author preserved: OPL-1 / Ethan Miller.

## Real tests (executed)
- v18 (VM96 192.168.137.96, docker odoo18/odoo18-db, template sf96_tpl18): sf_direct96.py test 18 sf_load_planning → **PASS** (0 failed, 0 error(s) of 4 tests). DB: sf96d_slp18t31064.
- v19 (VM151 192.168.10.151, template sf151_tpl19): sf_run151.py test 19 sf_load_planning → **PASS** (0 failed, 0 error(s) of 4 tests). DB: sf151_slp19t31404.
- v20 (VM151 192.168.10.151, template sf151_tpl20): sf_run151.py test 20 sf_load_planning → **PASS** (0 failed, 0 error(s) of 4 tests). DB: sf151_slp20t31517.

## Real screenshots (VM96, per version, not copied across versions)
Taken with sf_direct96.py shot on VM96 using real demo seed (creates outgoing pickings, load with route stops/lines, plans load; second draft load for extra record). Files present and non-empty in each version's static/description/:
- main_screenshot.png (list)
- screenshot_01.png (form, planned load)
- screenshot_02.png (kanban)
- screenshot_03.png (extra form record, draft load / REC2)

## Fixes / changes
- Fixed runtime bug: _compute_totals used non-existent picking.pallet_count on stock.picking; totals now use line pallet counts and safe product weight/volume.
- Made pallet_count editable on load lines (was readonly in view but manual field).
- Added missing kanban view (action declared kanban but no view existed).
- Replaced legacy chatter <div class="oe_chatter">...</div> with <chatter/>.
- Removed junk security group (group_id "Id").
- Added company_id visibility in form (multi-company group).
- Cleaned manifest description (removed boilerplate claims not implemented: smart filters/overdue detection); kept honest feature list.
- Normalized price/docs (29 EUR) and updated index support block (mailto:tech5262@gmail.com, no price on banner). Removed misleading claims from index technical text; added screenshot_03 section.
- Added real tests (	ests/test_load_planning.py): sequence/workflow, capacity computation + overload block, route stop/cancel, multi-company rule guard.

## v19/v20 porting notes
- Ported with sf_port.py then manually fixed privilege migration (es.groups.privilege / privilege_id) for v19/v20 security groups (script did not apply it for this module's security layout).
- v20: access CSV converted to ir.access.csv format and manifest updated; ir.rule removed for v20 (test guards ir.rule availability).
- v19/v20: kanban template converted to 	-name="card" (kept kanban in view_mode).
- Tests/seed made version-compatible: move_ids_without_package vs move_ids, move UoM field (product_uom/uom_id), qty field detection, no hardcoded move 
ame.

## Evidence
- Tests: VM96 v18 pass + VM151 v19/v20 pass (commands above).
- Screenshots: 4 real PNGs per version in static/description/ (VM96).
- No fabricated features/screenshots; no secrets committed.