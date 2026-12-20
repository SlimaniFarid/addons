# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestInventoryAccuracyRate(TransactionCase):
    def test_create_and_workflow(self):
        rec = self.env['sf.inventory_accuracy_rate'].create({
            'zone': 'Zone A',
            'period': '2026-12',
            'lines_counted': 200,
            'lines_matched': 196,
            'ira_percent': 98.0,
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
