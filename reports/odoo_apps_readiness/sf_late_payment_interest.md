# sf_late_payment_interest readiness

- Module: `sf_late_payment_interest`
- Version: 20.0.1.0.0 (manifest preserved; author/license/price unchanged)
- Date: 2026-12-23
- VM/tests: 192.168.10.151 (VM151, /opt/odoo/20 source install, sf151_tpl20 template clone)

## Validation
- Install: OK (fresh DB from template, module installed with dependencies `base,account,mail`)
- Tests: 0 failed, 0 error(s) of 4 tests (`--test-enable --test-tags /sf_late_payment_interest`, sync_ok)
- Screenshots: real screenshots captured on VM96 (192.168.137.96) for Odoo 20 using demo records created via XML-RPC seed (no home screen, no access error, no empty UI). Extra record screenshot included (`screenshot_03.png`).

## Fixes / Porting
- Added real `TransactionCase` tests (`tests/test_sf_late_payment_interest.py`) covering create/sequence, compute action (no overdue invoices), compute with overdue posted customer invoice (skips only if no sale journal/account available in test DB), and workflow (computed -> invoiced -> reset draft).
- Fixed workflow/UI coherence: added `Compute Interest`, `Mark Invoiced`, and `Reset to Draft` buttons; fixed list badge decorations to match real states (draft/computed/invoiced); added search view (My Records, Draft/Computed/Invoiced filters).
- Implemented real interest computation in `action_computed`: scans posted overdue customer invoices (residual > 0, past due date + grace days) and computes `total_interest` and `invoice_count`.
- Removed junk security group (`group_id` / "Id") from `security/security.xml`.
- Cleaned model structure (merged duplicate `_inherit` booster class into main model; kept `active`/`user_id`).
- Kept manifest `author`/`website`/`license`/`price` unchanged (price 29.95 EUR, not a frozen-price module; no change justified for this small single-model tool).
- Regenerated `static/description/index.html` with required support section (`mailto:tech5262@gmail.com`, no invented promises) and no price on banner; kept banner/icon/assets.
- Ported to Odoo 20 via `sf_port.py` then verified: `res.groups.privilege` + `privilege_id` migration; access CSV converted to `security/ir.access.csv` (Odoo 20 format) and manifest updated; ir.rule record removed for Odoo 20 compatibility; kanban `t-name="card"`; manifest version `20.0.1.0.0`.

## Price
- Kept at 29.95 EUR (unchanged). Simple single-model workflow/calculation tool; no price increase/decrease justified.

## Evidence
- `static/description/main_screenshot.png` (list view, Odoo 20)
- `static/description/screenshot_01.png` (form view, Odoo 20)
- `static/description/screenshot_02.png` (kanban view, Odoo 20)
- `static/description/screenshot_03.png` (extra computed record form, Odoo 20)
- `static/description/index.html` (support mailto:tech5262@gmail.com, no price)
- `static/description/banner.png` (no price)
- `static/description/icon.png`
