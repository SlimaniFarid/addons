# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfMaintenanceIntake(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.equipment = cls.env['maintenance.equipment'].create({
            'name': 'Test Compressor A1',
        })
        cls.user = cls.env['res.users'].create({
            'name': 'Intake User',
            'login': 'sf_intake_test_user',
            'email': 'sf_intake_test@example.com',
        })

    def test_01_create_sequence_and_defaults(self):
        rec = self.env['sf.maintenance.intake'].create({
            'description': 'Motor overheating on startup',
            'equipment_id': self.equipment.id,
            'priority': 'high',
            'assigned_team': 'Mechanical',
        })
        self.assertTrue(rec.name.startswith('MRI/'))
        self.assertEqual(rec.state, 'submitted')
        self.assertEqual(rec.company_id, self.env.company)
        self.assertTrue(rec.user_id)
        self.assertTrue(rec.active)

    def test_02_workflow_and_resolution(self):
        rec = self.env['sf.maintenance.intake'].create({
            'description': 'Leak detected on hydraulic line',
            'equipment_id': self.equipment.id,
            'priority': 'urgent',
            'requested_by_id': self.user.id,
            'user_id': self.user.id,
        })
        self.assertEqual(rec.state, 'submitted')
        rec.action_triaged()
        self.assertEqual(rec.state, 'triaged')
        rec.action_in_progress()
        self.assertEqual(rec.state, 'in_progress')
        rec.write({'resolution_note': 'Replaced seal and tested.'})
        rec.action_resolved()
        self.assertEqual(rec.state, 'resolved')
        self.assertEqual(rec.resolution_note, 'Replaced seal and tested.')

    def test_03_refresh_business_posts_chatter(self):
        rec = self.env['sf.maintenance.intake'].create({
            'description': 'Routine intake check',
            'equipment_id': self.equipment.id,
        })
        before = len(rec.message_ids)
        rec.action_refresh_business()
        self.assertGreater(len(rec.message_ids), before)
