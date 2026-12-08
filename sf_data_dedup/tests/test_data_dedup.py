# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestDataDedup(TransactionCase):
    def test_scan_flow(self):
        self.env['res.partner'].create({'name': 'Acme Duplicate'})
        self.env['res.partner'].create({'name': 'Acme Duplicate'})
        scan = self.env['sf.dedup.scan'].create({'strategy': 'exact_name'})
        self.assertTrue(scan.name and scan.name != 'New')
        self.assertEqual(scan.state, 'draft')
        scan.action_scan()
        self.assertEqual(scan.state, 'done')
        self.assertTrue(scan.group_ids)
        group = scan.group_ids[0]
        group.action_mark_merged()
        self.assertEqual(group.state, 'merged')
