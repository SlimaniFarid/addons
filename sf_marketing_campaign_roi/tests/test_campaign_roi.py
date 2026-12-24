# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestMarketingCampaignRoi(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = cls.env.user

    def test_01_create_and_sequence(self):
        rec = self.env['sf.marketing_campaign_roi'].create({
            'campaign_name': 'Spring Promo',
            'channel': 'email',
            'spend': 100.0,
            'revenue_generated': 250.0,
            'leads_generated': 10,
            'conversions': 3,
        })
        self.assertTrue(rec.name.startswith('MAR/'))
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.user_id, self.user)
        # ROI = ((250-100)/100)*100 = 150%
        self.assertAlmostEqual(rec.roi_percent, 150.0, places=2)

    def test_02_workflow_and_actions(self):
        rec = self.env['sf.marketing_campaign_roi'].create({
            'campaign_name': 'Trade Show Q2',
            'channel': 'trade_show',
            'spend': 500.0,
            'revenue_generated': 500.0,
        })
        self.assertAlmostEqual(rec.roi_percent, 0.0, places=2)
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
        rec.action_refresh_business()
        self.assertTrue(rec.message_ids)

    def test_03_zero_spend(self):
        rec = self.env['sf.marketing_campaign_roi'].create({
            'campaign_name': 'Organic Social',
            'channel': 'social',
            'spend': 0.0,
            'revenue_generated': 100.0,
        })
        self.assertAlmostEqual(rec.roi_percent, 0.0, places=2)
