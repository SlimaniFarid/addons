# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestEmployeeReferral(TransactionCase):
    def test_referral_flow(self):
        employee = self.env['hr.employee'].create({'name': 'Referring Employee'})
        rec = self.env['sf.referral'].create({
            'referrer_id': employee.id,
            'candidate_name': 'Jane Candidate',
            'position': 'Sales Representative',
            'bonus_amount': 1000.0,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'referred')
        rec.action_interviewing()
        self.assertEqual(rec.state, 'interviewing')
        rec.hired = True
        rec.hire_date = '2026-12-01'
        rec.action_hired()
        self.assertEqual(rec.state, 'hired')
        rec.bonus_paid = True
        self.assertTrue(rec.bonus_paid)
