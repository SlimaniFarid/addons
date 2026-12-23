{
    'name': 'Maintenance Cost Tracker',
    'version': '18.0.1.0.0',
    'category': 'Maintenance',
    'summary': 'Track maintenance costs per equipment: preventive, corrective, parts and labor.',
    'description': """
Maintenance Cost Tracker
========================

Track maintenance costs per equipment: preventive, corrective, parts and labor.

Key features
------------
* Link cost records to maintenance equipment
* Track preventive, corrective, and parts costs by period
* Automatic total cost computation
* Workflow: Draft, Submitted, Done
* Kanban and list views with chatter and activities
* Responsible user assignment and company tracking

Getting started
---------------
Install and start creating records immediately.
No configuration needed.
""",
    'author': 'Ethan Miller',
    'license': 'OPL-1',
    'images': ['static/description/banner.png'],
    'price': 11.95,
    'currency': 'EUR',
    'depends': ['base', 'mail', 'maintenance'],
    'data': ['security/security.xml', 'security/ir.model.access.csv', 'data/data.xml', 'views/views.xml'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
