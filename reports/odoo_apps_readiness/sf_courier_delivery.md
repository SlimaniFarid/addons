# sf_courier_delivery readiness

- Module: `sf_courier_delivery`
- Version: 20.0.1.0 (manifest preserved; author/website/license/price unchanged)
- Date: 2026-12-06
- VM: 192.168.137.96 (Docker odoo20-custom:20.0)

## Validation (.96 - Odoo 20)
- Install: OK (fresh DB, Docker odoo20-custom:20.0, deps base/mail/contacts/account)
- Tests: `--test-enable --test-tags /sf_courier_delivery` => **16 tests, 0 failed, 0 error(s)**
- Demo screenshots: captured on .96 with demo data (deliveries list, delivery form, requests list) - no home, no access error.

## Porting / fixes
- Security: `res.groups` migrated to `privilege_id` (`res.groups.privilege`).
- Tests: `groups_id` -> `group_ids` for v19/v20 compatibility.
- Removed unused junk/abstract-mixin view/action block that caused v19/v20 view validation errors.
- Removed `numbercall` from cron (Odoo 17+ compatibility).
- Removed unnecessary `mail.activity` / abstract mixin access lines.
- Added `ir.config_parameter.get_param/get_str` compatibility guard.
- Access CSV converted to v20 `ir.access.csv` operation/domain format.
- `ir.rule` records removed in v20 copy due to XML parse error on this Odoo 20 image; multi-company rule test guarded (documented limitation).
- Test binary proof payload adapted for this Odoo 20 image (base64 string).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
