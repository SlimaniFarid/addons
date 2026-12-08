# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestDividendRegister(TransactionCase):
    def test_declaration_flow(self):
        partner = self.env['res.partner'].create({'name': 'Shareholder A'})
        rec = self.env['sf.dividend'].create({
            'shareholder_id': partner.id,
            'declaration_date': '2026-12-01',
            'per_share_amount': 2.5,
            'shares_held': 1000.0,
            'gross_amount': 2500.0,
            'withholding_percent': 15.0,
            'payment_date': '2026-12-20',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'declared')
        rec.action_approved()
        self.assertEqual(rec.state, 'approved')
        rec.action_paid()
        self.assertEqual(rec.state, 'paid')
