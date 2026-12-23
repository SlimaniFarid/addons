{
    'name': 'Lead Scoring Engine',
    'version': '18.0.1.0.0',
    'category': 'Sales/CRM',
    'summary': 'Configurable lead scoring rules and lead score tracking for CRM pipelines.',
    'description': """
Lead Scoring Engine
===================

Track lead scores and define configurable scoring rules to help sales teams
prioritize CRM leads.

**Key features**

* Lead score records linked to CRM leads
* Configurable scoring rules (operator, score value, sequence)
* Workflow states for scoring rules and lead scores
* Kanban, list, and form views
* Chatter tracking and activities
* Multi-company support

**Getting started**

Install the module, create scoring rules, then score leads from the Lead Scores menu.
""",
    'author': 'Ethan Miller',
    'website': 'https://www.smartersaas.com',
    'license': 'OPL-1',
    'price': 17.95,
    'currency': 'EUR',
    'depends': ['crm', 'mail'],
    'data': [
        'security/sf_lead_scoring_ai_security.xml',
        'security/ir.model.access.csv',
        'data/sf_lead_scoring_ai_sequence.xml',
        'views/scoring_rule_views.xml',
        'views/lead_score_views.xml',
        'views/sf_lead_scoring_ai_menus.xml',
    ],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
}
