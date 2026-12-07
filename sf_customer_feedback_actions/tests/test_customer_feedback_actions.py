# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged
from odoo import fields

@tagged('post_install', '-at_install')
class TestCustomerFeedbackActions(TransactionCase):
    def test_feedback_action_flow(self):
        partner = self.env['res.partner'].create({'name': 'ACME'})
        rec = self.env['sf.feedback.action'].create({
            'partner_id': partner.id,
            'feedback_summary': 'Delivery was late',
            'source': 'complaint',
            'action': 'Review carrier SLA',
            'due_date': fields.Date.today(),
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'open')
        rec.action_in_progress()
        self.assertEqual(rec.state, 'in_progress')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
        rec.action_customer_validated()
        self.assertEqual(rec.state, 'customer_validated')
