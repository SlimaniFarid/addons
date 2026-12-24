{
    'name': 'MCP Server PRO',
    'version': '19.0.1.0',
    'category': 'Productivity',
    'summary': 'Connect AI assistants to your Odoo instance securely',
    'description': """
MCP Server PRO
==============

Connect AI assistants to your Odoo instance securely through a controlled HTTP endpoint.

Key features
------------
* Configure MCP servers with API key authentication
* Restrict which Odoo models are exposed to AI assistants
* Issue and rotate API tokens per server
* Log incoming requests with status and response time
* Automatic cleanup of old request logs

Getting started
---------------
Install the module, create a server, set an API key, and configure the allowed models.
""",
    'author': 'Ethan Miller',
    'license': 'OPL-1',
    'price': 17.95,
    'currency': 'EUR',
    'depends': ['base', 'mail'],
    'data': [
        'security/sf_mcp_server_pro_security.xml',
        'security/ir.model.access.csv',
        'views/mcp_server_views.xml',
        'views/mcp_token_views.xml',
        'views/mcp_log_views.xml',
        'data/ir_cron_data.xml',
    ],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
