# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestDamagedGoodsLog(TransactionCase):
    def test_damage_flow(self):
        product = self.env['product.product'].create({'name': 'Fragile Widget'})
        rec = self.env['sf.damaged.goods'].create({
            'product_id': product.id,
            'quantity': 5.0,
            'cause': 'carrier',
            'responsible': 'carrier',
            'estimated_cost': 250.0,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'open')
        rec.action_investigated()
        self.assertEqual(rec.state, 'investigated')
        rec.recovered = True
        rec.action_closed()
        self.assertEqual(rec.state, 'closed')
