# sf_corporate_secretary readiness

- Module: `sf_corporate_secretary`
- Version: 19.0.1.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-06
- VM: 192.168.137.96 (Docker odoo:19.0)

## Validation (.96 - Odoo 19)
- Install: OK (fresh DB, Docker odoo:19.0, deps base/mail/contacts)
- Tests: `--test-enable --test-tags /sf_corporate_secretary` => **10 post-tests, 0 failed, 0 error(s)** (sf_corporate_secretary: 12 test cases executed, 769 queries)
- Demo screenshots: captured on .96 with demo data (meetings list, meeting form, formalities list) - no home, no access error.

## Porting (v18 -> v19)
- Security: `res.groups` migrated to `privilege_id` (`res.groups.privilege`).
- Tests: `groups_id` -> `group_ids` for v19 compatibility.
- Model: `create` methods made batch-compatible (`@api.model_create_multi`).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
