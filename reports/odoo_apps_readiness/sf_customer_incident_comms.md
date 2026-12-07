# sf_customer_incident_comms readiness

- Module: `sf_customer_incident_comms`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-07
- VM: 192.168.137.96 (Docker odoo:18.0)

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo18, deps base/sale/mail)
- Tests: `--test-enable --test-tags /sf_customer_incident_comms` => **1 test, 0 failed, 0 error(s)** (3 test cases executed)
- Demo screenshots: captured on .96 with demo data (list, form, kanban) - no home, no access error.

## Fixes applied (quality)
- Added minimal real `TransactionCase` test (communication workflow).
- Removed unused junk security group.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
