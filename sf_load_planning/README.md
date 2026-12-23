# sf_load_planning - Load & Pallet Planning

Build truck loads from outgoing pickings with capacity checks (weight, volume, pallets), route stops and a simple lifecycle.

## Quick Install

```bash
cp -r sf_load_planning /path/to/odoo/addons/
./odoo-bin -i sf_load_planning -d your_database
```

## Dependencies

`base, stock, mail`

## Workflow

- Create a load plan: carrier, vehicle, warehouse, departure, capacities.
- Assign outgoing deliveries and route stops.
- Plan (capacity validated) -> Loaded -> Departed -> Completed.

## Features

- Load plans with carrier, vehicle reference, warehouse and departure date.
- Assign outgoing pickings to loads and link them to route stops.
- Capacity checks for weight, volume and pallets with overload flags; planning blocked on overload.
- Sequenced route stops with planned arrival times.
- Lifecycle: Draft, Planned, Loaded, Departed, Completed, Cancelled.
- Multi-company support.
- Chatter and activities on load plans.
- Access groups: Load Planning User and Manager.

## Compatibility

| Odoo Version | Status |
|--------------|--------|
| 18.0 | Primary target |
| 19.0 | Compatible |
| 20.0 | Compatible |
| Editions | Community & Enterprise |

## License & Support

- **License:** OPL-1 - one-time purchase, lifetime usage
- **Support:** tech5262@gmail.com
- **Author:** Ethan Miller
- **Price:** 29 EUR (one-time)
