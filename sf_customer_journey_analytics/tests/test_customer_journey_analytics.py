# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerJourneyAnalytics(TransactionCase):
    def test_journey_flow(self):
        rec = self.env['sf.customer_journey_analytics'].create({
            'stage_name': 'Evaluation',
            'avg_days_in_stage': 3.5,
            'conversion_rate': 42.0,
            'drop_off_percent': 18.0,
            'improvement_action': 'Add guided demo',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
