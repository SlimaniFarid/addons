from odoo.tests import TransactionCase


class TestSfApiIntegrationLog(TransactionCase):

    def test_create_and_submit(self):
        rec = self.env['sf.api_integration_log'].create({
            'integration_name': 'ERP Sync',
            'endpoint': 'https://api.example.com/orders',
            'direction': 'outbound',
            'status': 'success',
            'latency_ms': 120.5,
        })
        self.assertEqual(rec.state, 'draft')
        self.assertTrue(rec.name.startswith('API/'))
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')

    def test_action_done(self):
        rec = self.env['sf.api_integration_log'].create({
            'integration_name': 'Webhook',
            'endpoint': '/webhook',
            'direction': 'inbound',
            'status': 'error',
            'error_message': 'Timeout',
        })
        rec.action_done()
        self.assertEqual(rec.state, 'done')
