# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestInventoryRevaluation(TransactionCase):
    def test_create_and_workflow(self):
        rec = self.env['sf.inventory_revaluation'].create({
            'period': '2026-12',
            'revaluation_method': 'average',
            'adjustment_amount': 1500.0,
            'reason': 'Supplier price correction',
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
