# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase
from odoo import fields

class TestIcNetting(TransactionCase):
    def test_session_create_compute(self):
        company_a = self.env.company
        company_b = self.env['res.company'].create({'name': 'IC Netting Company B'})
        session = self.env['sf.ic.netting.session'].create({
            'period_start': fields.Date.today().replace(month=1, day=1),
            'period_end': fields.Date.today(),
            'company_ids': [(6, 0, [company_a.id, company_b.id])],
        })
        self.assertTrue(session.name)
        self.assertEqual(session.state, 'draft')
        session.action_compute()
        self.assertEqual(session.state, 'computed')
