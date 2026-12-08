# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestEmployeeAssetReturn(TransactionCase):
    def test_return_flow(self):
        employee = self.env['hr.employee'].create({'name': 'Asset Employee'})
        rec = self.env['sf.asset.return'].create({
            'employee_id': employee.id,
            'asset_type': 'laptop',
            'return_due': '2026-12-20',
            'condition': 'good',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'pending')
        rec.returned_date = '2026-12-18'
        rec.action_returned()
        self.assertEqual(rec.state, 'returned')
        rec.deposit_released = True
        self.assertTrue(rec.deposit_released)
