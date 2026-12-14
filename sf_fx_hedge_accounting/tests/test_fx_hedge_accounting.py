# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestFxHedgeAccounting(TransactionCase):
    def _make(self, **kw):
        vals = {
            'designation': 'cash_flow',
            'effectiveness_percent': 98.5,
        }
        vals.update(kw)
        return self.env['sf.fx_hedge_accounting'].create(vals)

    def test_create_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertTrue(rec.active)

    def test_workflow(self):
        rec = self._make()
        rec.action_in_progress()
        self.assertEqual(rec.state, 'in_progress')
        rec.action_review()
        self.assertEqual(rec.state, 'review')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_refresh_business(self):
        rec = self._make()
        rec.action_refresh_business()
        self.assertTrue(rec.message_ids)
