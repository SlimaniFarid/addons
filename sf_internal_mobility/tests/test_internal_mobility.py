# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase
from odoo import fields

class TestInternalMobility(TransactionCase):
    def test_create_and_workflow(self):
        rec = self.env['sf.internal.posting'].create({
            'title': 'Senior Accountant',
            'department': 'Finance',
            'open_until': fields.Date.today(),
            'hiring_manager_id': self.env.user.id,
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'posted')
        rec.action_screening()
        self.assertEqual(rec.state, 'screening')
        rec.action_filled()
        self.assertEqual(rec.state, 'filled')
