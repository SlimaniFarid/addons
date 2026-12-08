# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestEmployeeSurvey(TransactionCase):
    def test_survey_flow(self):
        rec = self.env['sf.employee_survey'].create({
            'survey_title': 'Q4 Pulse Survey',
            'survey_date': '2026-12-01',
            'invited_count': 120,
            'responded_count': 96,
            'enps_score': 42,
            'action_plan': '<p>Improve internal communication</p>',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
