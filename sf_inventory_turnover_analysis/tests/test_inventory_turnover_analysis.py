# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestInventoryTurnoverAnalysis(TransactionCase):
    def test_create_and_workflow(self):
        product = self.env['product.product'].create({'name': 'Turnover Product', 'type': 'consu'})
        rec = self.env['sf.inventory_turnover_analysis'].create({
            'product_id': product.id,
            'period': '2026-12',
            'cogs': 12000.0,
            'avg_inventory_value': 3000.0,
            'turnover_ratio': 4.0,
            'benchmark': 5.0,
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
