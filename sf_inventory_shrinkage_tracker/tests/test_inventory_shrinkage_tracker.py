# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestInventoryShrinkageTracker(TransactionCase):
    def test_create_and_workflow(self):
        rec = self.env['sf.inventory_shrinkage_tracker'].create({
            'period': '2026-12',
            'shrinkage_type': 'damage',
            'quantity': 3.0,
            'cost': 150.0,
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
