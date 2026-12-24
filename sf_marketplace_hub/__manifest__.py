{
    'name': 'Marketplace Hub',
    'version': '19.0.1.0',
    'category': 'Sales',
    'summary': 'Multi-vendor marketplace: channels, vendors, listings and payouts in one hub',
    'description': """
Marketplace Hub
===============

Manage multi-vendor marketplaces inside Odoo.

Key features
------------
* Define marketplaces with currency and company
* Register vendors per marketplace with a commission rate
* Track product listings with sold quantity, sold amount and commission
* Create and follow vendor payouts (draft, approved, paid)
* Kanban and list views for marketplaces

Install and start creating records immediately.
""",
    'author': 'Ethan Miller',
    'license': 'OPL-1',
    'price': 17.95,
    'currency': 'EUR',
    'depends': ['base', 'sale', 'account', 'product'],
    'data': ['security/marketplace_security.xml', 'security/ir.model.access.csv', 'data/marketplace_data.xml', 'views/marketplace_views.xml', 'views/marketplace_menus.xml'],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
