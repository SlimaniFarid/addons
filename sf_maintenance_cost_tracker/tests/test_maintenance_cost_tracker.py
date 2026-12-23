# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfMaintenanceCostTracker(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.equipment = cls.env['maintenance.equipment'].create({
            'name': 'Test Compressor A1',
        })
        cls.group_field = 'group_ids' if 'group_ids' in cls.env['res.users']._fields else 'groups_id'
        cls.group_user = cls.env.ref('sf_maintenance_cost_tracker.group_maintenance_cost_tracker_user')

    def _create_record(self, **vals):
        data = {
            'equipment_id': self.equipment.id,
            'period': '2026-03',
            'preventive_cost': 100.0,
            'corrective_cost': 50.0,
            'parts_cost': 25.0,
        }
        data.update(vals)
        return self.env['sf.maintenance_cost_tracker'].create(data)

    def test_sequence_total_and_workflow(self):
        rec = self._create_record()
        self.assertTrue(rec.name.startswith('MAI/'))
        self.assertEqual(rec.state, 'draft')
        self.assertAlmostEqual(rec.total_cost, 175.0, places=2)
        rec.write({'preventive_cost': 200.0})
        rec.invalidate_recordset()
        self.assertAlmostEqual(rec.total_cost, 275.0, places=2)
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_refresh_business_posts_message(self):
        rec = self._create_record(period='2026-04')
        before = len(rec.message_ids)
        rec.action_refresh_business()
        rec.invalidate_recordset()
        self.assertGreater(len(rec.message_ids), before)

    def test_responsible_default_and_company(self):
        rec = self._create_record()
        self.assertEqual(rec.company_id, self.company)
        self.assertTrue(rec.user_id)
