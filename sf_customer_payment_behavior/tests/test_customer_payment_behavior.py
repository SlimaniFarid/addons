# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerPaymentBehavior(TransactionCase):
    def test_behavior_flow(self):
        partner = self.env['res.partner'].create({'name': 'Payment Customer'})
        rec = self.env['sf.customer_payment_behavior'].create({
            'partner_id': partner.id,
            'avg_days_to_pay': 28.0,
            'trend': 'stable',
            'risk_score': 35,
            'credit_action': 'Standard terms',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
