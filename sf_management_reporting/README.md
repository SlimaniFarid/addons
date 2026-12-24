# sf_management_reporting â€” Monthly Management Report Pack

Board-ready monthly pack: revenue, costs, margin KPIs vs previous month with commentary.

## Quick Install

```bash
cp -r sf_management_reporting /path/to/odoo/addons/
./odoo-bin -i sf_management_reporting -d your_database
```

## Dependencies

`base, account, sale, purchase, mail`

## Workflow

- Create report (month period).
- Compute KPIs from posted entries.
- Add KPI lines and commentary, finalize.

## Features

- Revenue â€” Posted customer invoices untaxed total for the month.
- Vendor Costs â€” Posted vendor bills untaxed total.
- Gross Margin â€” Margin and margin % computed automatically.
- Trend â€” Revenue vs previous month with delta %.
- KPI Lines â€” Custom KPIs with previous values and delta %.
- Commentary â€” Executive commentary per report.
- Finalize â€” Freeze the pack once final.
- Multi-Company â€” Per-entity packs.
- Standard Modules Only â€” base, account, sale, purchase, mail.

## Compatibility

| Odoo Version | Status |
|--------------|--------|
| 18.0 | Primary target |
| 19.0 | Compatible |
| Editions | Community & Enterprise |
| Hosting | Odoo.sh, on-premise, Docker |

## License & Support

- **License:** OPL-1 â€” one-time purchase, lifetime usage
- **Support:** tech5262@gmail.com
- **Author:** Ethan Miller
- **Price:** â‚¬17.95 (one-time)
