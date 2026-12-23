# sf_laundry readiness

- Module: `sf_laundry`
- Version: 20.0.1.0.0 (manifest preserved except version bump for target series; author/website/license/price unchanged)
- Date: 2026-12-23
- VM/tests: 192.168.10.151 (VM151, Odoo 20 venv, sf151_tpl20 template clone)

## Validation
- Install: OK (fresh DB, VM151 /opt/odoo/20 venv (fresh cloned DB from sf151_tpl20), deps `base,mail,contacts,account`)
- Tests: 0 failed, 0 error(s) of 14 tests (`--test-enable --test-tags /sf_laundry`, post_install, 16 test cases reported)
- Screenshots: real screenshots captured on 192.168.137.96 (VM96, Odoo 20 container) using XML-RPC seeded demo records (no home screen, no access error, no empty UI). Extra record screenshot included (`screenshot_03.png`).

## Fixes / Porting
- Fixed broken report action xmlids (root cause of prior `test_fail_or_warn_rc`): `action_deliver()` and tests referenced `sf_laundry.report_delivery_ticket` / `report_deposit_receipt` but XML report actions are declared as `action_report_*`; corrected code and tests.
- Fixed item type creation: added missing `api` import and `@api.model_create_multi` on `sf.laundry.item.type.create()`; safe `company_id` default.
- Fixed cron/activity dedup: removed invalid `mail.activity.done` access (not a field on Odoo 18 mail.activity) and guarded todo lookup/scheduling in mixin.
- Fixed workflow bug exposed during validation: `action_start()`/`action_ready()` no longer overwrite lost items, so lost-item delivery block works correctly.
- Fixed manager-only test setup: ensured test user has laundry manager group with cross-version group field compat (`users`/`user_ids`).
- Fixed v20 `ir.config_parameter` API compat (`get_param`/`get_str` fallback) used for delivery delay and slow-threshold settings.
- Removed junk security group (`group_id` / "Id").
- View hardening: Odoo expression invisibles and `<chatter/>` on order/item forms (legacy chatter not used).
- v20 porting: manifest version bumped to 20.0; added `res.groups.privilege` and switched groups to `privilege_id`; converted access CSV to v20 `ir.access.csv` format (`operation/domain`, model names, mail.activity mapping, mixin row skipped); removed ir.rule records for v20 per port rule; stripped `report_file` from report actions; kanban card template preserved.
- Test/user compat kept (`group_ids`/`groups_id`, `user_ids`/`users` detection in tests).

## Price
- Kept at 25.95 EUR (unchanged). Not a frozen-price module; no increase/decrease justified. Laundry/dry-cleaning operations module with order+item workflow, item types/pricing, cron alerts, QWeb reports, and settings.

## Evidence
- `static/description/main_screenshot.png` (list view, Odoo 20)
- `static/description/screenshot_01.png` (form view, Odoo 20)
- `static/description/screenshot_02.png` (kanban view, Odoo 20)
- `static/description/screenshot_03.png` (extra ready-order form, Odoo 20)
- `static/description/index.html` (support mailto:tech5262@gmail.com, no price)
- `static/description/banner.png` (no price)
- `static/description/icon.png`
