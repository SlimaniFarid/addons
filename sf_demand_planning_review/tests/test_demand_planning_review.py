# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestDemandPlanningReview(TransactionCase):
    def test_review_flow(self):
        product = self.env['product.product'].create({'name': 'Forecast Widget'})
        rec = self.env['sf.demand_planning_review'].create({
            'product_id': product.id,
            'period': '2026-12',
            'forecast_qty': 500.0,
            'actual_qty': 465.0,
            'bias_percent': -7.0,
            'parameter_tuning': 'Reduce safety factor for Q1',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
