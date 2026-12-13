# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestFreightQuoteCompare(TransactionCase):
    def _make(self, **kw):
        vals = {
            'shipment_ref': 'SHP-001',
            'carrier_id': self.env['res.partner'].create({'name':'Carrier A','is_company':True}).id,
            'base_cost': 1000.0,
            'surcharges': 50.0,
            'transit_days': 3,
        }
        vals.update(kw)
        return self.env['sf.freight.quote'].create(vals)

    def test_create_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'received')
        self.assertTrue(rec.active)

    def test_award_lost(self):
        rec = self._make()
        rec.action_awarded()
        self.assertEqual(rec.state, 'awarded')
        rec2 = self._make(shipment_ref='SHP-002')
        rec2.action_lost()
        self.assertEqual(rec2.state, 'lost')

    def test_refresh_business(self):
        rec = self._make()
        rec.action_refresh_business()
        self.assertTrue(rec.message_ids)
