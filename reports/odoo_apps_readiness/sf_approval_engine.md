# sf_approval_engine

- Status: **READY_FOR_SALE** (evidence-based)
- Module: `sf_approval_engine` (Universal Approval Engine)
- Version: 18.0.1.0.0
- License: LGPL-3 (protected, unchanged)
- Author: Ethan Miller (protected, unchanged)
- Website: (protected, unchanged)
- Pricing: 49.0 EUR (set as fair non-free price per request)

## Evidence

### Install
- Install smoke (sf_tpl clone, VM 192.168.137.18): **installed** (`reports/sf_batch_install.jsonl`).

### Tests
- `--test-enable --test-tags /sf_approval_engine` on cloned DB (sf_tpl2), VM 192.168.137.18, 2026-12-01: **0 failed, 0 error(s), 8 tests**.
- Fixes applied during validation:
  - `tests/test_approval.py`: replaced dependency on `base.model_purchase_order` with `base.model_res_partner`; removed unused `product.product`/`res.partner` creation to keep tests aligned with manifest deps (`base, mail`).
  - `models/approval_template.py`: `action_approve`/`action_reject` create history with `sudo()` (audit record creation by approver); `_is_applicable`/`_prepare_steps` now honor `request.amount` when no linked document record is present (fixes amount-threshold skip).

### Security / ACL
- Access rules present: `security/ir.model.access.csv` (template/step user read; request user read/write/create; history user read; manager full).
- History creation is system-generated via sudo in approve/reject flows; reviewed as acceptable audit behavior.

### Demo / Assets
- Demo data declared in manifest: `data/approval_data.xml`.
- Icon/banner/index/screenshots present in `static/description/` (real screenshots captured by Playwright batch).

### Documentation
- `static/description/index.html` present (pilot custom page preserved).
- Screenshots: `main_screenshot.png`, `screenshot_01.png`, `screenshot_02.png`, `screenshot_03.png`.

### Protected fields
- `author`, `website`, `license` verified unchanged against `reports/protection/original_manifest_values.json`.

## Notes / Residual risk
- Functional validation was performed via module tests and install smoke; broader end-to-end business workflow validation in a full demo DB is recommended before production deployment.
