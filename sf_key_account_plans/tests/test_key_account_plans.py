# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase


class TestKeyAccountPlans(TransactionCase):

    def test_create_and_workflow(self):
        partner = self.env['res.partner'].create({'name': 'Key Customer'})
        plan = self.env['sf.account.plan'].create({
            'partner_id': partner.id,
            'plan_year': 2026,
            'revenue_target': 100000.0,
            'review_date': '2026-12-31',
        })
        self.assertTrue(plan.name)
        self.assertEqual(plan.state, 'draft')
        plan.action_active()
        self.assertEqual(plan.state, 'active')
        plan.action_review()
        self.assertEqual(plan.state, 'review')
        plan.action_closed()
        self.assertEqual(plan.state, 'closed')

    def test_refresh_business(self):
        partner = self.env['res.partner'].create({'name': 'Refresh Customer'})
        plan = self.env['sf.account.plan'].create({
            'partner_id': partner.id,
            'plan_year': 2026,
        })
        plan.action_refresh_business()
        self.assertTrue(plan.id)
