{
    'name': 'Load & Pallet Planning',
    'version': '19.0.1.0.0',
    'category': 'Inventory/Inventory',
    'summary': 'Build truck loads from pickings with capacity checks (weight, volume, pallets), route stops and load manifest',
    'description': """
Load Planning
=============

Build truck loads from outgoing pickings, control capacity by weight, volume and pallets,
and track route stops through a simple load lifecycle.

Key features
------------
* Create load plans with carrier, vehicle, warehouse and departure date
* Assign outgoing deliveries to a load and sequence route stops
* Capacity checks for weight, volume and pallet count with overload flags
* Workflow: Draft, Planned, Loaded, Departed, Completed, Cancelled
* Chatter and activities on load plans
* Multi-company support and dedicated access groups
""",
    'author': 'Ethan Miller',
    'license': 'OPL-1',
    'price': 29.0,
    'currency': 'EUR',
    'depends': ['base', 'stock', 'mail'],
    'data': [
        'security/load_security.xml',
        'security/ir.model.access.csv',
        'data/load_data.xml',
        'views/load_views.xml',
    ],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
