# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfMarketingBudgetTracker(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = cls.env['res.users'].create({
            'name': 'Marketing Budget User',
            'login': 'sf_mkt_budget_test_user',
            'email': 'sf_mkt_budget_test@example.com',
        })

    def _create_budget(self, **vals):
        payload = {
            'channel': 'digital',
            'fiscal_year': 2026,
            'budget': 5000.0,
            'spent': 1200.0,
            'leads_generated': 42,
            'cost_per_lead': 28.57,
            'user_id': self.user.id,
        }
        payload.update(vals)
        return self.env['sf.marketing_budget_tracker'].create(payload)

    def test_01_create_defaults_and_sequence(self):
        rec = self._create_budget()
        self.assertTrue(rec.name.startswith('MAR/'))
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.company_id, self.env.company)
        self.assertEqual(rec.user_id, self.user)
        self.assertTrue(rec.active)
        self.assertEqual(rec.channel, 'digital')

    def test_02_workflow_and_chatter(self):
        rec = self._create_budget(channel='events', budget=10000.0)
        before = len(rec.message_ids)
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        self.assertGreater(len(rec.message_ids), before)
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_03_refresh_business_posts_message(self):
        rec = self._create_budget(channel='content')
        before = len(rec.message_ids)
        rec.action_refresh_business()
        self.assertGreater(len(rec.message_ids), before)
