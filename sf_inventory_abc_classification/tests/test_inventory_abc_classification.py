# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestInventoryAbcClassification(TransactionCase):
    def test_create_and_workflow(self):
        product = self.env['product.product'].create({'name': 'ABC Product', 'type': 'consu'})
        rec = self.env['sf.inventory_abc_classification'].create({
            'product_id': product.id,
            'annual_value': 5000.0,
            'movement_class': 'fast',
            'abc_class': 'a',
            'count_frequency': 'monthly',
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
