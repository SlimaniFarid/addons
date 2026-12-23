{
    'name': 'Maintenance Schedule Optimizer',
    'version': '19.0.1.0.0',
    'category': 'Manufacturing/Maintenance',
    'summary': 'Optimize maintenance schedules: equipment criticality, usage and production impact.',
    'description': """
Maintenance Schedule Optimizer
==============================

Optimize maintenance schedules: equipment criticality, usage and production impact.

**Why you need this**

Stop losing time on spreadsheets and manual tracking.
This module gives your team a dedicated tool inside Odoo,
fully integrated with maintenance equipment and chatter.

**Key features**

* Simple workflow from draft to submitted to done
* Kanban and list views for quick planning
* Equipment criticality and recommended maintenance window
* Responsible user assignment with chatter tracking
* Multi-company ready

**Getting started**

Install and start creating records immediately.
No complex configuration required.

""",
    'author': 'Ethan Miller',
    'license': 'OPL-1',
    'price': 11.95,
    'currency': 'EUR',
    'depends': ['base', 'maintenance', 'mail'],
    'data': ['security/security.xml', 'security/ir.model.access.csv', 'data/data.xml', 'views/views.xml'],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
