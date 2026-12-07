# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerFeedbackAnalytics(TransactionCase):
    def test_feedback_analytics_flow(self):
        rec = self.env['sf.customer_feedback_analytics'].create({
            'period': '2026-12',
            'feedback_source': 'survey',
            'theme': 'Delivery speed',
            'sentiment': 'negative',
            'frequency': 12,
            'action_priority': 'high',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_in_progress()
        self.assertEqual(rec.state, 'in_progress')
        rec.action_review()
        self.assertEqual(rec.state, 'review')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
