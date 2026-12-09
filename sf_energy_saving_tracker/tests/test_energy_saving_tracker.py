# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfEnergySavingTracker(TransactionCase):

    def _make(self, **kw):
        vals = {
            'initiative': 'LED lighting retrofit',
            'investment': 12000.0,
            'annual_saving': 4000.0,
            'payback_years': 3.0,
            'co2_reduction_tons': 18.5,
        }
        vals.update(kw)
        return self.env['sf.energy_saving_tracker'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.investment, 12000.0)

    def test_workflow_submitted_done(self):
        rec = self._make()
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_responsible_default(self):
        rec = self._make()
        self.assertEqual(rec.user_id, self.env.user)
        self.assertTrue(rec.active)
