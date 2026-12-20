# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestInventoryCountVariance(TransactionCase):
    def test_create_and_workflow(self):
        product = self.env['product.product'].create({'name': 'Variance Product', 'type': 'consu'})
        rec = self.env['sf.inventory_count_variance'].create({
            'product_id': product.id,
            'zone': 'Zone B',
            'variance_qty': -2.0,
            'variance_value': -120.0,
            'reason_code': 'process',
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
