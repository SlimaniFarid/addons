# SF Management Reporting - Readiness (v19)

## Module
- Name: `sf_management_reporting` (Monthly Management Report Pack)
- Version: `19.0.1.0.0`
- Category: Accounting/Finance
- Author/License: Ethan Miller / OPL-1 (preserved)
- Dependencies: `base, account, sale, purchase, mail`

## Price
- Manifest price kept: **17.95 EUR** (OPL-1) - unchanged.
- Justification: small-scope management reporting pack (2 models, KPI compute from posted invoices/bills, KPI lines, commentary, workflow). Existing manifest price is coherent for scope.
- Normalization fix: `PRICING.md` and `README.md` previously showed EUR 249 (inconsistent template text); corrected to EUR 17.95 to match manifest. No inflated/unjustified price.

## What was checked/fixed
- Reviewed models/views/security/data/tests/index for v18/v19/v20.
- No functional code bug found in compute/finalize/sequence/KPI delta logic; tests cover create/sequence/defaults/overdue, compute/finalize/KPI delta, and chatter refresh.
- v19/v20 porting state verified: `res.groups.privilege` present, kanban template uses `t-name="card"`, chatter uses `<chatter/>`, v20 access file uses `ir.access.csv` (v20 format), v19 keeps `ir.model.access.csv`.
- v20 ir.rule intentionally absent (Odoo 20 incompatible ir.rule model) - consistent with porting rules; v18/v19 keep multi-company rule.
- Regenerated clean `static/description/index.html` (support mail `mailto:tech5262@gmail.com`, no price on banner/page). Regenerated banners (no price). Copied/kept icon.
- Screenshots taken as real VM96 captures per version (not copied across versions).

## Tests (real)
- v18 (VM96, Odoo 18 docker, template `sf96_tpl18`): PASS
  - `0 failed, 0 error(s) of 3 tests` (test tags `/sf_management_reporting`)
  - DB: `sf96d_smr18t5896`
- v19 (VM151, Odoo 19, template `sf151_tpl19`): PASS
  - `0 failed, 0 error(s) of 3 tests`, `5 tests 1.21s 327 queries`
  - DB: `sf151_smr19t105925`
- v20 (VM151, Odoo 20, template `sf151_tpl20`): PASS
  - `0 failed, 0 error(s) of 3 tests`, `5 tests 1.01s 281 queries`
  - DB: `sf151_smr20t105925`

## Screenshots (real, VM96)
- v18: `main_screenshot.png` (42285), `screenshot_01.png` (68718), `screenshot_02.png` (36672), `screenshot_03.png` (61044)
- v19: `main_screenshot.png` (42775), `screenshot_01.png` (68587), `screenshot_02.png` (36920), `screenshot_03.png` (66254)
- v20: `main_screenshot.png` (42032), `screenshot_01.png` (67908), `screenshot_02.png` (38715), `screenshot_03.png` (64720)
- Captured via `sf_direct96.py shot` on VM96 (odoo18/19/20 containers). Extra record screenshot_03.png included (rec2). No copied screenshots across versions.

## VM evidence / notes
- VM96 used for v18 tests and all screenshots (authoritative).
- VM151 used for v19/v20 CLI tests.
- VM96 incident: postgres "too many clients already" occurred during clone/test/shot attempts; handled by restarting `odoo18-db` (and once `odoo18`) via ssh/docker restart, then retry. No unrelated DBs dropped (only temporary sf96d_smr18s* test DBs from this module cleaned up).

## Evidence
- Test logs summarized above (VM96/VM151 command outputs).
- Screenshot files in `sf_management_reporting/static/description/` per version.
- Readiness file: `reports/odoo_apps_readiness/sf_management_reporting.md`.

## Status
- READY_FOR_SALE (all 3 versions: tests pass + real screenshots + index/support + price normalized).
