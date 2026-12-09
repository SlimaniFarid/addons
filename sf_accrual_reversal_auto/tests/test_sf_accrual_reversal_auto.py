# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfAccrualReversalAuto(TransactionCase):

    def test_reversal_creation(self):
        rec = self.env['sf.accrual_reversal_auto'].create({
            'accrual_ref': 'ACCR-2026-001',
            'period': '2026-03-01',
            'reversal_period': '2026-04-01',
            'amount': 12500.0,
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.accrual_ref, 'ACCR-2026-001')

    def test_reversal_amount_update(self):
        rec = self.env['sf.accrual_reversal_auto'].create({
            'accrual_ref': 'ACCR-2026-002',
            'period': '2026-05-01',
            'amount': 800.0,
        })
        rec.amount = 950.0
        self.assertEqual(rec.amount, 950.0)
