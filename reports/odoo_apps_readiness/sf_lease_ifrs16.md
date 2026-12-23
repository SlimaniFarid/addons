# sf_lease_ifrs16 readiness

- Module: sf_lease_ifrs16
- Version: 18.0.1.0.0 (manifest preserved except justified price alignment; author/license/currency unchanged)
- Date: 2026-12-23
- VM: 192.168.137.96 (screenshots); 192.168.10.151 (v19/v20 tests)

## Validation
- v18 install/tests: OK on VM96 (odoo18 container, fresh DB cloned from sf96_tpl18), --test-enable --test-tags /sf_lease_ifrs16 => **0 failed, 0 error(s) of 3 tests**.
- v19 install/tests: OK on VM151 (odoo19-cli, fresh DB cloned from sf151_tpl19), --test-enable --test-tags /sf_lease_ifrs16 => **0 failed, 0 error(s) of 3 tests**.
- v20 install/tests: OK on VM151 (odoo20-cli, fresh DB cloned from sf151_tpl20), --test-enable --test-tags /sf_lease_ifrs16 => **0 failed, 0 error(s) of 3 tests**.
- Demo screenshots: captured on VM96 with real seeded data (list, form, kanban, extra form screenshot_03) - no home, no access error, no copied screenshots across versions.

## Fixes / Porting
- Price: set to EUR 49.00 (justified for IFRS 16/ASC 842 lease accounting scope: PV/liability/ROU measurement, amortization schedule, journal posting, modification re-measurement, PDF report). Aligned manifest/README/PRICING (were inconsistent: 17.95 vs 349).
- Security: removed junk group group_id (name Id); removed non-essential implied group ccount.group_account_invoice (not required; avoids v19/v20 group xmlid drift).
- Fix: payment journal counterpart now uses journal.default_account_id (Odoo 18+ compatible) instead of removed payment_credit_account_id.
- Fix: exempt-lease schedule generation keeps opening/interest/principal/closing liability at 0.0 (previously produced negative closing liability).
- Tests: added real TransactionCase tests (	ests/test_lease_ifrs16.py) covering schedule generation/measurement, exempt lease, and modification re-measurement.
- Port v19/v20: privilege migration (
es.groups.privilege / privilege_id), v20 access CSV converted to ir.access.csv format, v20 ir.rule records removed, report_file stripped for v20, chatter converted to <chatter/>, kanban template converted to 	-name=card, versions/manifests updated.
- Index: regenerated with support mailto:tech5262@gmail.com; banner has no price. Screenshots real (VM96) list/form/kanban + extra form (screenshot_03).

## Evidence
- static/description/main_screenshot.png
- static/description/screenshot_01.png
- static/description/screenshot_02.png
- static/description/screenshot_03.png
- static/description/index.html (support mail: tech5262@gmail.com)
- static/description/icon.png
- static/description/banner.png (no price)
- 	ests/test_lease_ifrs16.py
