# sf_kyc_aml readiness

- Module: `sf_kyc_aml`
- Version: 20.0.1.0.0
- Date: 2026-12-23
- VM: VM151 192.168.10.151 (tests) + VM96 192.168.137.96 (screenshots)
- Price: EUR 11.95 (unchanged; small compliance workflow module, justified)
- Author/website/license preserved (`Ethan Miller`, OPL-1)

## Validation
- Install/tests: VM151 fresh cloned DB `sf151_ska20t22457` => `0 failed, 0 error(s) of 4 tests` (`--test-enable --test-tags /sf_kyc_aml`, 6 tests/0.29s stats line). Post-rule-revert confirmation: `sf151_ska20t23058` => `0 failed, 0 error(s) of 4 tests`.
- Screenshots: VM96 real capture (main_screenshot.png 30559, screenshot_01.png 70997, screenshot_02.png 39586, screenshot_03.png 75005).
- Demo data used for screenshots: Acme Trading LLC (pending high-risk customer), Nordic Supplies OY (approved overdue vendor review), John Mercer (approved low-risk UBO).

## Fixes / Porting
- Added real `TransactionCase` tests (`tests/test_sf_kyc_aml.py`): create/sequence, approve/review dates, reject/expire, screening/overdue.
- Removed junk security group (`group_id` "Id").
- Cleaned model: merged booster fields into main model, fixed overdue compute to use `next_review_date` (depends on last_review_date/review_frequency_months/state), kept `active`/`user_id`.
- Views: added search filters (My Records/Pending/Approved/Overdue/High Risk/Archived/group by), added kanban view, added responsible user, replaced legacy chatter with `<chatter/>`, kept clean XML order.
- Index regenerated with support mail (`mailto:tech5262@gmail.com`), no price on banner; category corrected to Finance/Compliance.
- v19/v20 port: manifest version bumped, security converted to `res.groups.privilege`/`privilege_id`, kanban template converted to `t-name="card"`. v20 access converted to `ir.access.csv` (operation/domain format) and manifest updated. Multi-company ir.rule kept on v18/v19; removed on v20 after ParseError on VM151 (v20 rule format incompatibility) - documented.

## Evidence
- `static/description/main_screenshot.png`
- `static/description/screenshot_01.png`
- `static/description/screenshot_02.png`
- `static/description/screenshot_03.png`
- `static/description/index.html` (support block present)
- `static/description/icon.png`
- `static/description/banner.png`
