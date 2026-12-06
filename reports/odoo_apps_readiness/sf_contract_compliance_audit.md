# sf_contract_compliance_audit readiness
- Module: `sf_contract_compliance_audit`
- Version: 19.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-06
- VM: 192.168.137.96 (Docker Odoo 19)
## Validation (.96 - Odoo 19)
- Install: OK (fresh DB, deps base/purchase/account/mail)
- Tests: `--test-enable --test-tags /sf_contract_compliance_audit` => **2 tests, 0 failed, 0 error**
- Demo screenshots: captured on .96 (list/form/kanban) - no home, no access error.
## Evidence
- `static/description/main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `index.html`, `icon.png`, `banner.png`
## Notes
- v19 port: security privilege; tests added.
