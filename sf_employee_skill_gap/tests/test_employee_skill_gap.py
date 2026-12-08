# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestEmployeeSkillGap(TransactionCase):
    def test_gap_flow(self):
        employee = self.env['hr.employee'].create({'name': 'Skill Employee'})
        rec = self.env['sf.employee_skill_gap'].create({
            'employee_id': employee.id,
            'role': 'Sales Manager',
            'required_skills': 'CRM, negotiation, forecasting',
            'actual_skills': 'CRM, negotiation',
            'gap_analysis': '<p>Forecasting skill gap identified</p>',
            'training_plan': 'Forecasting course in Q1',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
