# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestEmployeeEngagementAction(TransactionCase):
    def test_action_flow(self):
        rec = self.env['sf.employee_engagement_action'].create({
            'action': 'Flexible hours pilot',
            'source_survey': 'Q4 Engagement Survey',
            'owner_id': self.env.user.id,
            'due_date': '2026-12-31',
            'impact': 'high',
            'status_note': 'Pilot starting in January',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
