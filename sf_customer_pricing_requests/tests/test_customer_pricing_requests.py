# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerPricingRequests(TransactionCase):
    def test_pricing_flow(self):
        partner = self.env['res.partner'].create({'name': 'Pricing Customer'})
        product = self.env['product.product'].create({'name': 'Widget A'})
        rec = self.env['sf.pricing.request'].create({
            'partner_id': partner.id,
            'product_id': product.id,
            'requested_qty': 100.0,
            'quoted_price': 42.0,
            'target_price': 38.0,
            'response_hours': 6.0,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'received')
        rec.action_quoted()
        self.assertEqual(rec.state, 'quoted')
        rec.outcome = 'won'
        rec.action_decided()
        self.assertEqual(rec.state, 'decided')
