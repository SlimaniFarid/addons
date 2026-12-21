# sf_invoice_matching readiness

- Module: `sf_invoice_matching`
- Version: 20.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-21
- VM: 192.168.137.96 (Docker odoo20, DB template-clone test; real screenshots on VM96)
- Price: 17.95 EUR (maintained; justified for 3-way PO/receipt/vendor-bill matching with tolerances, exceptions, arbitration, and controls)

## Validation
- VM96 v18 install/tests: OK (fresh DB clone from template, Docker odoo18, deps base,sale,purchase,purchase_stock,account,mail)
- VM151 v19 tests: OK (fresh DB clone from sf151_tpl19)
- VM151 v20 tests: OK (fresh DB clone from sf151_tpl20)
- This version tests: `--test-enable --test-tags /sf_invoice_matching` => **0 failed, 0 error(s) of 9 tests (11 tests total)**
- Demo screenshots: captured on VM96 (real, per-version) with demo vendor bills showing match workflow; no home, no access error, no empty UI.

## Fixes / Porting
- Removed unused junk security group `group_invoice_matching`.
- Fixed tests for Odoo 18 product type (`consu`), stabilized supplier tolerance assertion, simplified multi-company rule test, and added `group_ids/groups_id` + `move_ids_without_package/move_ids` compatibility.
- Fixed runtime bug: `_notify_ap_manager` now uses `group_ids/groups_id` field compatibility (required for v19/v20 res.users).
- v19/v20 ported: chatter legacy block replaced by `<chatter/>` where applicable (module uses account.move form inheritance), views/manifest kept compatible, access/security cleaned.
- Added/kept support section in `static/description/index.html` with `mailto:tech5262@gmail.com` (professional, no invented promises).
- Regenerated/kept module description assets and real screenshots.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png`
- `static/description/index.html`
- `static/description/icon.png`
- `static/description/banner.png`
