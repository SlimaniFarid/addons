# sf_it_asset_management readiness

- Module: `sf_it_asset_management`
- Version: 18.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-21
- VM: 192.168.137.96 (Docker odoo18, DB template-clone test; real screenshots on VM96)
- Price: 25.95 EUR (maintained; justified for IT asset lifecycle, assignments, license seats, and warranty tracking)

## Validation
- VM96 v18 install/tests: OK (fresh DB clone from template, Docker odoo18, deps base,hr)
- VM151 v19 tests: OK (fresh DB clone from sf151_tpl19)
- VM151 v20 tests: OK (fresh DB clone from sf151_tpl20)
- This version tests: `--test-enable --test-tags /sf_it_asset_management` => **0 failed, 0 error(s) of 12 tests (14 tests total)**
- Demo screenshots: captured on VM96 (real, per-version) with demo assets/assignments/license data; no home, no access error, no empty UI.

## Fixes / Porting
- Removed unused junk security groups (`group_id`, `group_user`) from security.
- Fixed tests for v19/v20 `group_ids/groups_id` compatibility.
- Fixed assignment lifecycle: active assignment now updates asset assignee/state fields reliably on create/write/close; create uses `@api.model_create_multi`.
- Enforced manager-only asset retirement (`group_it_asset_manager`).
- v19/v20 ported (manifest/access/security/views as required by port rules); v20 incompatible company rules handled per project rule.
- Added/kept support section in `static/description/index.html` with `mailto:tech5262@gmail.com` (professional, no invented promises).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png`
- `static/description/index.html`
- `static/description/icon.png`
- `static/description/banner.png`
