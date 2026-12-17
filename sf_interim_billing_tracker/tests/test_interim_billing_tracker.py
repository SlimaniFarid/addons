# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase
from odoo import fields

class TestInterimBillingTracker(TransactionCase):
    def test_create_and_workflow(self):
        partner = self.env['res.partner'].create({'name': 'Billing Customer'})
        rec = self.env['sf.interim.billing'].create({
            'project_ref': 'Project Alpha',
            'partner_id': partner.id,
            'total_contract': 100000.0,
            'percent_complete': 40.0,
            'billed_to_date': 40000.0,
            'next_milestone': fields.Date.today(),
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'active')
        rec.action_final_billing()
        self.assertEqual(rec.state, 'final_billing')
        rec.action_closed()
        self.assertEqual(rec.state, 'closed')
