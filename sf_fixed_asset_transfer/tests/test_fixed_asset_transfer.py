# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfFixedAssetTransfer(TransactionCase):

    def _make(self, **kw):
        vals = {
            'asset_ref': 'FA-001',
            'from_company': 'Entity A',
            'to_company': 'Entity B',
            'transfer_value': 12000.0,
            'transfer_date': '2026-12-31',
        }
        vals.update(kw)
        return self.env['sf.fixed_asset_transfer'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.company_id, self.env.company)

    def test_workflow(self):
        rec = self._make()
        rec.action_in_progress()
        self.assertEqual(rec.state, 'in_progress')
        rec.action_review()
        self.assertEqual(rec.state, 'review')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_responsible_default(self):
        rec = self._make()
        self.assertTrue(rec.active)
        self.assertEqual(rec.user_id, self.env.user)
