{
    'name': 'Maintenance Request Intake',
    'version': '19.0.1.0.0',
    'category': 'Manufacturing/Maintenance',
    'summary': 'Internal maintenance request intake: priority triage, assignment and resolution tracking.',
    'description': """
Maintenance Request Intake
==========================

Internal maintenance request intake: priority triage, assignment and resolution tracking.

**Why you need this**

Stop losing maintenance requests in chats and spreadsheets.
This module gives your team a dedicated intake and follow-up tool inside Odoo,
fully integrated with maintenance equipment and chatter.

**Key features**

* Simple workflow from submitted to triaged, in progress, and resolved
* Kanban and list views for quick triage
* Search filters for My Records, status, and archived requests
* Responsible user and requester tracking
* Chatter and activities for follow-up

**Getting started**

Install and start creating maintenance intake requests immediately.
No complex configuration required.

""",
    'author': 'Ethan Miller',
    'license': 'OPL-1',
    'images': ['static/description/banner.png'],
    'price': 11.95,
    'currency': 'EUR',
    'depends': ['base', 'maintenance', 'mail'],
    'data': ['security/security.xml', 'security/ir.model.access.csv', 'data/data.xml', 'views/views.xml'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
