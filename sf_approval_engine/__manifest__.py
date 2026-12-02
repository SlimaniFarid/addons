{
    'name': 'Universal Approval Engine',
    'version': '19.0.1.0.0',
    'category': 'Operations',
    'summary': 'Reusable multi-step approval workflows for any document (PO, expenses, leave, etc.)',
    'description': """
Approval Engine
===============

Reusable multi-step approval workflows for any document (PO, expenses, leave, etc.)

**Why you need this**

Stop losing time on spreadsheets and manual tracking.
This module gives your team a dedicated tool inside Odoo,
fully integrated with your existing data.

**Key features**

* One-click workflow from draft to done
* Kanban view for instant visual overview
* Smart filters (My records, To-do) save time daily
* Overdue detection highlights urgent items automatically
* Responsible user assignment with full tracking

**Getting started**

Install and start creating records immediately.
No configuration needed.

""",
    'author': 'Ethan Miller',
    'license': 'LGPL-3',
    'price': 49.0,
    'currency': 'EUR',
    'depends': ['base', 'mail'],
    'data': ['security/approval_security.xml', 'security/ir.model.access.csv', 'data/approval_data.xml', 'views/approval_views.xml', 'views/approval_menus.xml'],
    'demo': ['demo/approval_demo.xml'],
    'images': ['static/description/banner.png', 'static/description/main_screenshot.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
