# sf_credit_insurance readiness

- Module: `sf_credit_insurance`
- Version: 20.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-07
- VM: 192.168.137.96 (Docker odoo20-custom:20.0)

## Validation (.96 - Odoo 20)
- Install: OK (fresh DB, Docker odoo20-custom:20.0, deps base/account/mail)
- Tests: `--test-enable --test-tags /sf_credit_insurance` => **3 tests, 0 failed, 0 error(s)**
- Demo screenshots: captured on .96 with demo data (policies list, policy form, claims list) - no home, no access error.

## Porting / fixes
- Security: `res.groups` migrated to `privilege_id` (`res.groups.privilege`); removed non-essential `account.group_account_invoice` implied group for cross-version compatibility.
- Manifest data order fixed (security loaded before access CSV).
- Removed broken junk booster search/server-action view records from `ci_views.xml` (kept core policy/buyer/claim views).
- Access CSV converted to v20 `ir.access.csv` operation/domain format.
- Removed company ir.rule for v20 image compatibility (documented).

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/index.html` (requested structure)
- `static/description/icon.png`
- `static/description/banner.png`
