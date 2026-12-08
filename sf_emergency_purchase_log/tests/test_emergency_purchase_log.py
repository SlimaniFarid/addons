# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestEmergencyPurchaseLog(TransactionCase):
    def test_purchase_flow(self):
        vendor = self.env['res.partner'].create({'name': 'Emergency Vendor'})
        rec = self.env['sf.emergency.purchase'].create({
            'vendor_id': vendor.id,
            'reason': 'breakdown',
            'amount': 4500.0,
            'retro_po_ref': 'PO-2026-991',
            'justification': 'Production line stopped, urgent spare part',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'logged')
        rec.action_approved()
        self.assertEqual(rec.state, 'approved')
        rec.action_po_created()
        self.assertEqual(rec.state, 'po_created')
