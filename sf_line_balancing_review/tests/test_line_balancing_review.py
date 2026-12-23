# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase


class TestSfLineBalancingReview(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.product = cls.env['product.product'].create({
            'name': 'LBR Test Product',
            'type': 'consu',
        })
        cls.production = cls.env['mrp.production'].create({
            'product_id': cls.product.id,
            'product_qty': 10.0,
        })

    def test_01_create_and_workflow(self):
        rec = self.env['sf.line.balance'].create({
            'production_id': self.production.id,
            'takt_time_seconds': 60.0,
            'bottleneck_station': 'Station A',
            'findings': '<p>Cycle time exceeds takt.</p>',
            'rebalancing_plan': '<p>Move task to Station B.</p>',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_reviewed()
        self.assertEqual(rec.state, 'reviewed')
        rec.action_actions()
        self.assertEqual(rec.state, 'actions')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
        rec.action_reset_draft()
        self.assertEqual(rec.state, 'draft')

    def test_02_refresh_business(self):
        rec = self.env['sf.line.balance'].create({
            'production_id': self.production.id,
            'takt_time_seconds': 45.0,
        })
        # should not raise even when there are no done MOs with yield
        res = rec.action_refresh_business()
        self.assertTrue(res)
        self.assertTrue(rec.message_ids)
