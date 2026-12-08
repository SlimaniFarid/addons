# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestEhsInspectionSchedule(TransactionCase):
    def test_inspection_flow(self):
        rec = self.env['sf.ehs.inspection'].create({
            'site_area': 'Plant 1 / Warehouse',
            'inspection_type': 'fire',
            'scheduled_date': '2026-12-15',
            'inspector_id': self.env.user.id,
            'findings_count': 3,
            'checklist': '<p>Extinguishers checked</p>',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'scheduled')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
        rec.action_findings_tracked()
        self.assertEqual(rec.state, 'findings_tracked')
