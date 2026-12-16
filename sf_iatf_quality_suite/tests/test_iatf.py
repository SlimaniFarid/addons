# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestIatfQualitySuite(TransactionCase):
    def setUp(self):
        super().setUp()
        self.product = self.env['product.product'].create({'name': 'IATF Demo Part'})

    def test_fmea_workflow(self):
        fmea = self.env['iatf.fmea'].create({
            'fmea_type': 'dfmea',
            'product_id': self.product.id,
            'team_leader_id': self.env.user.id,
        })
        self.assertTrue(fmea.name)
        self.assertEqual(fmea.state, 'draft')
        fmea.action_start()
        self.assertEqual(fmea.state, 'in_progress')
        fmea.action_submit_review()
        self.assertEqual(fmea.state, 'review')
        fmea.action_approve()
        self.assertEqual(fmea.state, 'approved')

    def test_control_plan_create(self):
        plan = self.env['iatf.control.plan'].create({
            'product_id': self.product.id,
            'phase': 'prototype',
        })
        self.assertTrue(plan.name)
        self.assertEqual(plan.state, 'draft')
        plan.action_submit_review()
        self.assertEqual(plan.state, 'review')
