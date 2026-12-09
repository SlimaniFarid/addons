# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfEquipmentUtilization(TransactionCase):

    def setUp(self):
        super().setUp()
        self.equipment = self.env['maintenance.equipment'].create({
            'name': 'CNC Machine 1',
        })

    def _make(self, **kw):
        vals = {
            'equipment_id': self.equipment.id,
            'period': '2026-03',
            'available_hours': 160.0,
            'used_hours': 120.0,
            'utilization_percent': 75.0,
            'downtime_reason': 'Preventive maintenance',
        }
        vals.update(kw)
        return self.env['sf.equipment_utilization'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.equipment_id, self.equipment)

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
