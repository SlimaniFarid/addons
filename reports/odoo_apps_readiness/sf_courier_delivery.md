# sf_courier_delivery readiness

- Module: `sf_courier_delivery`
- Version: 18.0.1.0 (manifest preserved; author/website/license/price unchanged)
- Date: 2026-12-06
- VM: 192.168.137.96 (Docker odoo:18.0)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo18, deps base/mail/contacts/account)
- Tests: `--test-enable --test-tags /sf_courier_delivery` => **14 tests, 0 failed, 0 error(s)**
- Demo screenshots: captured on .96 with demo data (deliveries list, delivery form, requests list) - no home, no access error.

## Fixes applied (quality)
- Fixed tests import to include missing test module in `tests/__init__.py`.
- Fixed test robustness (valid base64 proof payloads, manager group setup, deterministic cron time, record-rule assertion via search).
- Fixed activity mixin (`activity_schedule` call signature / removed invalid `done` field check).
- Fixed invoice account lookup for Odoo 18 company field compatibility.
- Removed unused junk security group.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
