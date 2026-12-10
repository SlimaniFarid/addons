{
    'name': 'Field Service Offline-First Mobile',
    'version': '19.0.1.0',
    'category': 'Services',
    'summary': 'Offline sync management for field technicians with device, cache, and work-order tracking.',
    'description': """
Field Service Offline
=====================

Manage field technician devices, cached work orders, and sync logs for offline field operations.

**Key features**

* Technician device and sync status tracking
* Cached work-order records linked to project tasks
* Sync log history with conflict and error details
* Manual sync and cache reset actions

**Getting started**

Install, register a technician device, and start tracking sync and cached work orders.
""",
    'author': 'Ethan Miller',
    'license': 'OPL-1',
    'price': 25.95,
    'currency': 'EUR',
    'depends': ['base', 'stock', 'mail', 'hr', 'project'],
    'data': ['security/sf_field_service_offline_security.xml', 'security/ir.model.access.csv', 'views/fsoffline_menus.xml', 'data/fsoffline_data.xml'],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
