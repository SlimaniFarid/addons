# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfMaintenanceScheduleOptimizer(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.equipment = cls.env['maintenance.equipment'].create({
            'name': 'Test Line Pump A1',
        })
        cls.user = cls.env['res.users'].create({
            'name': 'Schedule User',
            'login': 'sf_sched_opt_test_user',
            'email': 'sf_sched_opt_test@example.com',
        })

    def test_01_create_sequence_and_defaults(self):
        rec = self.env['sf.maintenance_schedule_optimizer'].create({
            'equipment_id': self.equipment.id,
            'criticality': 'high',
            'optimal_frequency_days': 14,
            'production_impact': 'Stops filling line.',
            'recommended_window': 'Weekend shift',
            'user_id': self.user.id,
        })
        self.assertTrue(rec.name.startswith('MAI/'))
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.company_id, self.env.company)
        self.assertEqual(rec.user_id, self.user)
        self.assertTrue(rec.active)

    def test_02_workflow_and_chatter(self):
        rec = self.env['sf.maintenance_schedule_optimizer'].create({
            'equipment_id': self.equipment.id,
            'criticality': 'critical',
            'optimal_frequency_days': 7,
        })
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
        self.assertTrue(rec.message_ids)

    def test_03_refresh_business_posts_chatter(self):
        rec = self.env['sf.maintenance_schedule_optimizer'].create({
            'equipment_id': self.equipment.id,
            'criticality': 'medium',
        })
        before = len(rec.message_ids)
        rec.action_refresh_business()
        self.assertGreater(len(rec.message_ids), before)
