# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerIncidentComms(TransactionCase):
    def test_comm_flow(self):
        partner = self.env['res.partner'].create({'name': 'Incident Customer'})
        rec = self.env['sf.customer.comm'].create({
            'partner_id': partner.id,
            'incident_ref': 'INC-2026-001',
            'channel': 'email',
            'message_sent': '<p>Status update sent</p>',
            'customer_reaction': 'Acknowledged',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'planned')
        rec.action_sent()
        self.assertEqual(rec.state, 'sent')
        rec.action_feedback()
        self.assertEqual(rec.state, 'feedback')
