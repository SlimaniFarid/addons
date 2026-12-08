# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestEmployee1on1Tracker(TransactionCase):
    def test_meeting_flow(self):
        employee = self.env['hr.employee'].create({'name': 'Tracker Employee'})
        rec = self.env['sf.employee_1on1_tracker'].create({
            'employee_id': employee.id,
            'manager_id': self.env.user.id,
            'meeting_date': '2026-12-05',
            'topics': 'Progress on Q1 objectives',
            'mood': 'positive',
            'actions': 'Enroll in leadership training',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
