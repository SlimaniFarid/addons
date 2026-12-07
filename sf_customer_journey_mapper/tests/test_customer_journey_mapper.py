# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerJourneyMapper(TransactionCase):
    def test_mapper_flow(self):
        partner = self.env['res.partner'].create({'name': 'Mapper Customer'})
        rec = self.env['sf.customer_journey_mapper'].create({
            'partner_id': partner.id,
            'journey_stage': 'awareness',
            'experience_score': 7.0,
            'pain_points': 'Slow onboarding',
            'improvement': 'Add welcome kit',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
