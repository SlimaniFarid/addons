from datetime import timedelta

from odoo import fields
from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestMcpServer(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.server = cls.env['mcp.server'].create({
            'name': 'Test Server',
            'code': 'test1',
            'api_key': 'testapikey12345',
            'allowed_models': 'res.partner,product.product',
        })

    def test_server_creation(self):
        self.assertEqual(self.server.state, 'draft')
        self.assertEqual(self.server.code, 'test1')
        self.assertEqual(self.server.base_url, '/mcp/test1')

    def test_api_key_validation(self):
        with self.assertRaises(ValidationError):
            self.env['mcp.server'].create({
                'name': 'Bad Key',
                'code': 'bad',
                'api_key': 'short',
            })

    def test_allowed_models(self):
        self.assertIn('res.partner', self.server.get_model_list())
        self.assertIn('product.product', self.server.get_model_list())
        self.assertTrue(self.server.is_model_allowed('res.partner'))
        self.assertFalse(self.server.is_model_allowed('sale.order'))

    def test_token_creation_and_rotate(self):
        token = self.env['mcp.token'].create({
            'name': 'Test Token',
            'server_id': self.server.id,
            'token': 'tokenvalue123',
        })
        self.assertEqual(token.server_id, self.server)
        self.assertTrue(token.active)
        old = token.token
        token.action_rotate()
        self.assertNotEqual(token.token, old)
        self.assertTrue(len(token.token) >= 20)

    def test_log_creation_and_cleanup(self):
        log = self.env['mcp.request.log'].create({
            'server_id': self.server.id,
            'tool': 'search_res_partner',
            'model': 'res.partner',
            'status': 'success',
            'response_ms': 50,
        })
        self.assertEqual(log.server_id, self.server)
        self.assertEqual(log.status, 'success')
        # make it old and ensure autovacuum cleanup removes it
        self.env.cr.execute(
            "UPDATE mcp_request_log SET create_date=%s WHERE id=%s",
            (fields.Datetime.now() - timedelta(days=40), log.id),
        )
        self.env['mcp.request.log']._clean_old_logs()
        self.assertFalse(log.exists())

    def test_server_state_actions(self):
        self.server.action_activate()
        self.assertEqual(self.server.state, 'ready')
        self.server.action_reset()
        self.assertEqual(self.server.state, 'draft')
