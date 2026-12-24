# sf_marketplace_hub readiness

- Module: `sf_marketplace_hub`
- Date: 2026-12-24
- Price: 17.95 EUR (kept; reasonable for a small multi-vendor marketplace hub with 4 models, commission computation, and payout workflow). Author/license/website preserved.
- VM96: 192.168.137.96 (authoritative for v18 tests and all screenshots). VM151: 192.168.10.151 (v19/v20 CLI tests).

## Fixes / Porting
- Removed junk `group_id` security group (unused non-essential group).
- Removed broken dead `_RefreshBusiness` method in `marketplace_vendor.py` (referenced non-existent `partner_id` on marketplace and called `message_post` without mail thread).
- Removed misleading `tracking=True` on state fields (models do not inherit mail.thread); kept workflow/status fields and actions.
- Made payout creation `@api.model_create_multi` for cross-version compatibility.
- Added real kanban view for marketplaces and statusbar widgets on listing/payout forms.
- Cleaned manifest/README/index claims to match actual implemented features (no fabricated "smart filters/overdue/assignment" claims).
- v19/v20: ported via `sf_port.py`, then fixed security privilege migration (`res.groups.privilege` + `privilege_id`), converted v20 access CSV to `ir.access.csv` with module-prefixed group xmlids, and replaced SQL uniqueness constraints with `models.Constraint` for v19/v20.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png`
- `static/description/index.html` (support mailto:tech5262@gmail.com)
- `static/description/icon.png`
- `static/description/banner.png` (no price)

- Version: 18.0.1.0
- Worktree: `C:\Users\Administrateur\Documents\Default Project`

## Validation
- Install/test: OK on VM96 fresh DB (`sf96d_smh18t11718`), deps base/sale/account/product. `--test-enable --test-tags /sf_marketplace_hub` => **0 failed, 0 error(s) of 9 tests**.
- Screenshots: captured on VM96 Odoo 18 (real UI, seeded demo data: Web Store/B2B Portal marketplaces, vendors, listings, approved payout). List + form + kanban + extra record (screenshot_03).
