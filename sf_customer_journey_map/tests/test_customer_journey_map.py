# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerJourneyMap(TransactionCase):
    def test_journey_flow(self):
        partner = self.env['res.partner'].create({'name': 'Journey Customer'})
        rec = self.env['sf.customer_journey_map'].create({
            'partner_id': partner.id,
            'current_stage': 'awareness',
            'touchpoints': '<p>Website visit</p>',
            'next_milestone': 'Book a demo',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
