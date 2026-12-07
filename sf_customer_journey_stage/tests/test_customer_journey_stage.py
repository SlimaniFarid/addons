# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerJourneyStage(TransactionCase):
    def test_stage_flow(self):
        partner = self.env['res.partner'].create({'name': 'Stage Customer'})
        rec = self.env['sf.customer_journey_stage'].create({
            'partner_id': partner.id,
            'stage': 'awareness',
            'touchpoints': 3,
            'days_in_stage': 5,
            'next_action': 'Share case study',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
