{
    'name': 'Field Dispatch Board',
    'version': '18.0.1.0.0',
    'category': 'Operations',
    'summary': 'Field dispatch tickets with technician assignment, scheduling, and workflow tracking.',
    'description': """
Field Dispatch Board
====================

Manage field dispatch tickets with technician assignment, scheduling, and a clear workflow.

**Key features**

* Dispatch ticket workflow from new to done
* Technician and customer assignment
* Scheduled date and priority tracking
* Kanban, list, and form views
* Chatter and responsible user tracking

**Getting started**

Install and start creating dispatch tickets immediately.
""",
    'author': 'Ethan Miller',
    'website': 'https://www.smartersaas.com',
    'license': 'OPL-1',
    'price': 17.95,
    'currency': 'EUR',
    'depends': ['base', 'mail', 'account', 'stock'],
    'data': ['security/sf_field_dispatch_board_security.xml', 'security/ir.model.access.csv', 'data/sf_field_dispatch_board_sequence.xml', 'views/dispatch_ticket_views.xml', 'views/sf_field_dispatch_board_menus.xml'],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
}
