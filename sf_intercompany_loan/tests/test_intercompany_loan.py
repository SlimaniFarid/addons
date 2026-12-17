# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase
from odoo import fields

class TestIntercompanyLoan(TransactionCase):
    def test_create_and_workflow(self):
        rec = self.env['sf.intercompany_loan'].create({
            'lender_company': 'SF Algeria',
            'borrower_company': 'SF France',
            'principal': 50000.0,
            'rate_percent': 3.5,
            'start_date': fields.Date.today(),
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
