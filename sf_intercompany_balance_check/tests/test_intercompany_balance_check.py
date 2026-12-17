# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase
from odoo import fields

class TestIntercompanyBalanceCheck(TransactionCase):
    def test_create_and_explain(self):
        rec = self.env['sf.ic.balance.check'].create({
            'period_month': fields.Date.today().replace(day=1),
            'company_a': 'Company A',
            'company_b': 'Company B',
            'balance_a_books': 1000.0,
            'balance_b_books': 950.0,
            'difference': 50.0,
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'open')
        rec.action_explained()
        self.assertEqual(rec.state, 'explained')
        rec.action_resolved()
        self.assertEqual(rec.state, 'resolved')
