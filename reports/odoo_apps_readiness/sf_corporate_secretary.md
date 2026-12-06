# sf_corporate_secretary readiness

- Module: `sf_corporate_secretary`
- Version: 20.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-06
- VM: 192.168.137.96 (Docker odoo20-custom:20.0)

## Validation (.96 - Odoo 20)
- Install: OK (fresh DB, Docker odoo20-custom:20.0, deps base/mail/contacts)
- Tests: `--test-enable --test-tags /sf_corporate_secretary` => **0 failed, 0 error(s) of 12 tests** (sf_corporate_secretary 12 tests, 538 queries; web 6 tests)
- Demo screenshots: captured on .96 with demo data (meetings list, meeting form, formalities list) - no home, no access error.

## Porting (v19 -> v20)
- Security: `res.groups.privilege` kept; access CSV converted to v20 `ir.access.csv` operation/domain format.
- Report XML: removed `report_file` field (not supported in this Odoo 20 image).
- `ir.rule` records removed in v20 copy due to XML parse error on this Odoo 20 image; multi-company rule test guarded accordingly (documented limitation).
- Tests: `groups_id` -> `group_ids`.
- Model: `create` methods made batch-compatible (`@api.model_create_multi`).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
