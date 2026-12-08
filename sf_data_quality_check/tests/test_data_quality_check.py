# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestDataQualityCheck(TransactionCase):
    def test_check_flow(self):
        rec = self.env['sf.data_quality_check'].create({
            'check_name': 'Partner completeness',
            'model_checked': 'res.partner',
            'completeness_percent': 92.0,
            'accuracy_percent': 88.0,
            'issues_found': 12,
            'remediation': 'Backfill missing VAT numbers',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
