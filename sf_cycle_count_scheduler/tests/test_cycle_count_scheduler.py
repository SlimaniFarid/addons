# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCycleCountScheduler(TransactionCase):
    def test_count_flow(self):
        rec = self.env['sf.cycle.count'].create({
            'zone': 'WH/Stock/A1',
            'abc_class': 'a',
            'scheduled_date': '2026-12-10',
            'counted_lines': 40,
            'variance_lines': 2,
            'counter_id': self.env.user.id,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'scheduled')
        rec.action_counted()
        self.assertEqual(rec.state, 'counted')
        rec.action_approved()
        self.assertEqual(rec.state, 'approved')
