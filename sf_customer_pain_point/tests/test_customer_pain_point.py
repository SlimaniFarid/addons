# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerPainPoint(TransactionCase):
    def test_pain_flow(self):
        partner = self.env['res.partner'].create({'name': 'Pain Customer'})
        rec = self.env['sf.customer_pain_point'].create({
            'partner_id': partner.id,
            'pain_point': 'Slow reporting',
            'severity': 'major',
            'product_impact': 'Delayed decisions',
            'resolution_status': 'identified',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
