# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfAccrualProposals(TransactionCase):

    def test_accrual_creation(self):
        acc = self.env['sf.accrual'].create({
            'label': 'March payroll accrual',
            'period_month': '2026-03-01',
            'amount': 12500.0,
        })
        self.assertTrue(acc.name)
        self.assertEqual(acc.state, 'proposed')
        self.assertEqual(acc.amount, 12500.0)

    def test_accrual_amount_update(self):
        acc = self.env['sf.accrual'].create({
            'label': 'Bonus accrual',
            'period_month': '2026-04-01',
            'amount': 3000.0,
        })
        acc.amount = 3500.0
        self.assertEqual(acc.amount, 3500.0)
