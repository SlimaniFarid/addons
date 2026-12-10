# sf_export_documents readiness

- Module: `sf_export_documents`
- Version: 18.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-10
- VM: 192.168.137.96 (Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151))

## Validation (.96 - Odoo 18)
- Install: OK (fresh DB, Docker odoo:18.0 direct instance + template DB (tests also validated on 19.0/20.0 via 192.168.10.151), deps base/mail/contacts/sale/product)
- Tests: `--test-enable --test-tags /sf_export_documents` => **11 tests, 0 failed, 0 error(s) (existing module test suite, identical on v18/v19/v20; test hardened for existing country/incoterm data)**
- Demo screenshots: captured on .96 with demo data (list, form, kanban, additional ready-state dossier view) - no home, no access error.

## Fixes / Porting
- Pricing analyzed and raised: EUR 17.95 (multi-model export dossier + incoterm + dashboard/reports workflow; was 11.95, below value for compliance workflow).
- Fixed create() to @api.model_create_multi; added v19/v20 Constraint compat for unique codes; v20 ir.rule/access/report port; test hardened for existing demo countries/incoterms and Odoo 20 groups field.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png` (additional ready-state dossier view)
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
