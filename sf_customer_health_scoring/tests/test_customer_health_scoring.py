# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerHealthScoring(TransactionCase):
    def test_scoring_rule_flow(self):
        rec = self.env['sf.customer_health_scoring'].create({
            'rule_name': 'Payment late alert',
            'signal': 'payment_late',
            'weight': 2.0,
            'threshold': 30.0,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
