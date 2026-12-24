# sf_marketing_budget_tracker readiness

- Module: sf_marketing_budget_tracker
- Version: 19.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-24
- Price: 11.95 EUR (kept; simple channel budget tracker with workflow/chatter/kanban/list - price proportionate, no change justified)

## Validation
- v18 install/tests: VM96 (192.168.137.96) - 0 failed, 0 error(s) of 3 tests (VM96 192.168.137.96, fresh DB cloned from sf96_tpl18, -i sf_marketing_budget_tracker --test-enable --test-tags /sf_marketing_budget_tracker)
- v19 install/tests: 0 failed, 0 error(s) of 3 tests (VM151 192.168.10.151, fresh DB cloned from sf151_tpl19, -i sf_marketing_budget_tracker --test-enable --test-tags /sf_marketing_budget_tracker)
- v20 install/tests: 0 failed, 0 error(s) of 3 tests (VM151 192.168.10.151, fresh DB cloned from sf151_tpl20, -i sf_marketing_budget_tracker --test-enable --test-tags /sf_marketing_budget_tracker)
- This version (19.0) screenshots captured on VM96 (192.168.137.96) with real demo data (list, form, kanban, extra record form). No home screen, no access error, no empty UI.

## Fixes / Porting
- Added real minimal TransactionCase tests (	ests/test_sf_marketing_budget_tracker.py) covering create/sequence/defaults, workflow (draft->submitted->done) with chatter posting, and refresh action.
- Removed junk security group group_id ("Id") from security/security.xml.
- Cleaned view: replaced legacy <div class="oe_chatter"> with <chatter/>, added Submit/Mark Done buttons with state visibility, surfaced responsible user/company, added search view (My Records, status/channel/responsible filters/group-by).
- Fixed manifest description to match actual features (replaced unimplemented "To-do/overdue" claims with real filter/chatter tracking claims).
- Removed UTF-8 BOM from source XML/Python manifest files (BOM broke Odoo module manifest parsing on Linux/VM151).
- v19/v20 porting: privilege/group migration (
es.groups.privilege + privilege_id), access CSV converted to v20 ir.access.csv format (operation/domain) with correct model mapping sf.marketing_budget_tracker, removed non-essential sales_team.group_sale_salesman implied group, kanban template converted to v19/v20 card structure, manifest version/data refs updated, banners regenerated per version.

## Evidence
- static/description/main_screenshot.png (real VM96 screenshot, v19)
- static/description/screenshot_01.png (real VM96 screenshot, v19)
- static/description/screenshot_02.png (real VM96 screenshot, v19)
- static/description/screenshot_03.png (real VM96 screenshot, v19, extra record)
- static/description/index.html (support mailto:tech5262@gmail.com, no price on banner)
- static/description/icon.png
- static/description/banner.png (v19)
