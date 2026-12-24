# Readiness: sf_mcp_server_pro

- Module: `sf_mcp_server_pro`
- Name: MCP Server PRO
- Version: 18.0.1.0
- Status: **READY_FOR_SALE**
- Price: 17.95 EUR (kept; reasonable for a niche MCP/AI connector module; not a frozen-price module)

## What was validated
- Real install/tests executed on VM (not claimed without execution).
- Real screenshots captured on VM96 for Odoo 18 (not copied across versions).
- Support section in `static/description/index.html` includes `mailto:tech5262@gmail.com` (no invented promises).
- Banner has no price.

## Tests (real VM evidence)
- v18 (VM96, 192.168.137.96, template sf96_tpl18): PASS - 0 failed, 0 error(s) of 6 tests (DB `sf96d_smsp18t13330`, rc=0)
- v19 (VM151, 192.168.10.151, template sf151_tpl19): PASS - 0 failed, 0 error(s) of 6 tests (DB `sf151_smsp19t113348`, rc=0)
- v20 (VM151, 192.168.10.151, template sf151_tpl20): PASS - 0 failed, 0 error(s) of 6 tests (DB `sf151_smsp20t113372`, rc=0)

## Screenshots (real, VM96)
- Odoo 18: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` captured on VM96.
- Odoo 19: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` captured on VM96.
- Odoo 20: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png` captured on VM96.

## Fixes / changes applied
- Removed junk security groups (`group_user`, `group_id`, `group_system`) from security XML; kept real module groups.
- Normalized access to `base.group_user` (read) / `base.group_system` (manage) for reliable admin access.
- Fixed broken `mcp.request.log` autovacuum cleanup (invalid date arithmetic) to use `timedelta(days=30)`.
- Fixed broken token rotation (removed non-existent `ir.actions.server._generate_signing_token`) to use `secrets.token_urlsafe`.
- Removed broken `_RefreshBusiness` mixin that called `message_post` on a model without `mail.thread` and referenced non-existent fields; replaced with safe `action_refresh_business` on `mcp.request.log`.
- Fixed controller tool parsing for dotted Odoo model names (`res.partner` / `res_partner`) and made logging resilient (no API break on log failure).
- Added server kanban view and chatter on server form; moved token rotate button to form header.
- Cleaned manifest depends to `['base','mail']` (removed unused `sale/stock/account`); kept honest description.
- Removed committed `__pycache__` artifacts and stripped accidental UTF-8 BOM from source files.

## Porting (v19/v20)
- v19: converted groups to `res.groups.privilege` / `privilege_id` model, kanban template `t-name="card"` (kanban kept in view_mode).
- v20: same as v19 plus access CSV converted to `ir.access.csv` (operation/domain format) and manifest data reference updated.
- Index/banner regenerated/adjusted per version (no price on banner, correct version labels).

## Notes
- DB "too many clients" encountered on VM96 during early test attempt was handled by restarting `odoo18-db` container only; no unrelated DBs dropped.
- No secrets committed. No git history rewritten.
