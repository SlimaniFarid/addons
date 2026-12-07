# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerExpansionTracker(TransactionCase):
    def test_expansion_flow(self):
        partner = self.env['res.partner'].create({'name': 'ACME'})
        rec = self.env['sf.customer_expansion_tracker'].create({
            'partner_id': partner.id,
            'expansion_type': 'upsell',
            'opportunity_value': 2500.0,
            'probability': 40.0,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
