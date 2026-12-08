# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerPortalTasks(TransactionCase):
    def test_task_flow(self):
        partner = self.env['res.partner'].create({'name': 'Portal Task Customer'})
        rec = self.env['sf.portal.task'].create({
            'partner_id': partner.id,
            'title': 'Provide VAT certificate',
            'requested_from_customer': 'Please upload your VAT certificate',
            'due_date': '2026-12-20',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'requested')
        rec.action_in_progress()
        self.assertEqual(rec.state, 'in_progress')
        rec.customer_input = '<p>Certificate attached</p>'
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.validated = True
        rec.action_validated()
        self.assertEqual(rec.state, 'validated')
