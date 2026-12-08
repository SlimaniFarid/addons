# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestDisciplinaryAction(TransactionCase):
    def test_action_flow(self):
        employee = self.env['hr.employee'].create({'name': 'Disciplinary Employee'})
        rec = self.env['sf.disciplinary_action'].create({
            'employee_id': employee.id,
            'action_type': 'written',
            'action_date': '2026-12-01',
            'description': 'Written warning for repeated lateness',
            'expiry_date': '2027-06-01',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
