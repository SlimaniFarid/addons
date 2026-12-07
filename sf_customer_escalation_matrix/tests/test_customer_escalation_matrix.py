# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerEscalationMatrix(TransactionCase):
    def test_escalation_flow(self):
        user = self.env.ref('base.user_admin')
        rec = self.env['sf.customer_escalation_matrix'].create({
            'tier': 'gold',
            'level': 1,
            'contact_id': user.id,
            'response_minutes': 60,
            'authority': 'Can approve refunds up to 500 EUR',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
