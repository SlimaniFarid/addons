# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase
from odoo import fields

class TestInventoryAging(TransactionCase):
    def test_create_and_compute(self):
        rec = self.env['sf.aging.analysis'].create({
            'as_of_date': fields.Date.today(),
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_compute()
        self.assertEqual(rec.state, 'computed')
