# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfEnvironmentalWasteTracking(TransactionCase):

    def _make(self, **kw):
        vals = {
            'site': 'Plant 1',
            'waste_type': 'plastic',
            'quantity_kg': 250.0,
            'disposal_method': 'Recycling',
            'cost': 320.0,
            'recycled': True,
        }
        vals.update(kw)
        return self.env['sf.environmental_waste_tracking'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.waste_type, 'plastic')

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
