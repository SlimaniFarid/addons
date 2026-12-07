# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged
from odoo import fields


@tagged('post_install', '-at_install')
class TestCreditInsurance(TransactionCase):

    def test_policy_claim_flow(self):
        partner = self.env['res.partner'].create({'name': 'Insurer Co'})
        buyer = self.env['res.partner'].create({'name': 'Buyer Co'})
        policy = self.env['sf.ci.policy'].create({
            'insurer_id': partner.id,
            'policy_number': 'POL-001',
            'date_start': fields.Date.today(),
            'date_end': fields.Date.add(fields.Date.today(), days=365),
            'default_coverage_percent': 90.0,
        })
        self.assertTrue(policy.name.startswith('CIP/'))
        policy.action_activate()
        self.assertEqual(policy.state, 'active')

        limit = self.env['sf.ci.buyer'].create({
            'policy_id': policy.id,
            'partner_id': buyer.id,
            'requested_limit': 10000.0,
        })
        limit.action_mark_approved()
        self.assertEqual(limit.state, 'approved')
        self.assertEqual(limit.approved_limit, 10000.0)

        claim = self.env['sf.ci.claim'].create({
            'policy_id': policy.id,
            'buyer_id': limit.id,
            'overdue_amount': 5000.0,
            'claimed_amount': 4000.0,
            'filing_date': fields.Date.today(),
        })
        self.assertTrue(claim.name.startswith('CIC/'))
        self.assertEqual(claim.indemnity_amount, 3600.0)
        claim.action_submit()
        claim.action_accept()
        claim.action_mark_paid()
        self.assertEqual(claim.state, 'paid')
