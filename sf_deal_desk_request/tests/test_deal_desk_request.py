# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestDealDeskRequest(TransactionCase):
    def test_deal_flow(self):
        partner = self.env['res.partner'].create({'name': 'Deal Customer'})
        rec = self.env['sf.deal_desk_request'].create({
            'partner_id': partner.id,
            'deal_value': 150000.0,
            'complexity': 'complex',
            'legal_review': True,
            'finance_review': True,
            'decision': 'Approved with standard terms',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_in_progress()
        self.assertEqual(rec.state, 'in_progress')
        rec.action_review()
        self.assertEqual(rec.state, 'review')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
