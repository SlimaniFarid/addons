# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerPaymentPlan(TransactionCase):
    def test_plan_flow(self):
        partner = self.env['res.partner'].create({'name': 'Plan Customer'})
        rec = self.env['sf.customer_payment_plan'].create({
            'partner_id': partner.id,
            'total_amount': 3000.0,
            'installments': 3,
            'start_date': '2026-12-15',
            'paid_installments': 1,
            'notes': 'Monthly plan',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
