# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerOnboardingCost(TransactionCase):
    def test_cost_flow(self):
        partner = self.env['res.partner'].create({'name': 'Cost Customer'})
        rec = self.env['sf.customer_onboarding_cost'].create({
            'partner_id': partner.id,
            'setup_hours': 4.0,
            'training_hours': 2.0,
            'hourly_rate': 50.0,
            'total_cost': 300.0,
            'notes': 'Standard onboarding',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
