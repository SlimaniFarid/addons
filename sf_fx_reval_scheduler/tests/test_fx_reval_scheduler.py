# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestFxRevalScheduler(TransactionCase):
    def _make(self, **kw):
        vals = {
            'period_month': '2026-12-01',
            'total_gain': 120.0,
            'total_loss': 30.0,
            'item_count': 4,
        }
        vals.update(kw)
        return self.env['sf.fx.reval'].create(vals)

    def test_create_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertTrue(rec.active)

    def test_workflow(self):
        rec = self._make()
        rec.action_computed()
        self.assertEqual(rec.state, 'computed')
        rec.action_posted()
        self.assertEqual(rec.state, 'posted')

    def test_refresh_business(self):
        rec = self._make()
        rec.action_refresh_business()
        self.assertTrue(rec.message_ids)
