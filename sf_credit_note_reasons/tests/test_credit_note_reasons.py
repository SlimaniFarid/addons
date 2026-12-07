# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCreditNoteReasons(TransactionCase):
    def test_reason_flow(self):
        partner = self.env['res.partner'].create({'name': 'Test Customer'})
        rec = self.env['sf.credit.reason'].create({
            'reason': 'pricing_error',
            'partner_id': partner.id,
            'amount': 150.0,
            'root_cause': 'Wrong price applied',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'open')
        rec.action_analyzed()
        self.assertEqual(rec.state, 'analyzed')
        rec.action_closed()
        self.assertEqual(rec.state, 'closed')
