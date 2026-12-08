# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestDecisionLog(TransactionCase):
    def test_decision_flow(self):
        rec = self.env['sf.decision'].create({
            'title': 'Adopt quarterly pricing review',
            'date': '2026-12-01',
            'context': '<p>Options: monthly vs quarterly review</p>',
            'rationale': 'Quarterly aligns with planning cycle',
            'decision_maker_id': self.env.user.id,
            'review_date': '2027-03-01',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'recorded')
        rec.action_superseded()
        self.assertEqual(rec.state, 'superseded')
