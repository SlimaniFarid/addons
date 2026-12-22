# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase


class TestKpiTargetRegister(TransactionCase):

    def test_create_and_workflow(self):
        kpi = self.env['sf.kpi.definition'].create({
            'kpi_name': 'On-time delivery rate',
            'formula': 'Delivered on time / Total deliveries * 100',
            'frequency': 'monthly',
            'target_value': 95.0,
            'actual_value': 92.0,
            'unit': '%',
        })
        self.assertTrue(kpi.name)
        self.assertEqual(kpi.state, 'active')
        kpi.action_under_review()
        self.assertEqual(kpi.state, 'under_review')
        kpi.action_retired()
        self.assertEqual(kpi.state, 'retired')
