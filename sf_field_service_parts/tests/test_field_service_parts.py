# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfFieldServiceParts(TransactionCase):

    def setUp(self):
        super().setUp()
        self.product = self.env['product.product'].create({'name': 'Service Part A'})

    def _make(self, **kw):
        vals = {
            'technician_id': self.env.user.id,
            'product_id': self.product.id,
            'quantity': 2.0,
            'service_ref': 'SRV-2026-001',
            'vehicle_stock_ok': True,
        }
        vals.update(kw)
        return self.env['sf.field_service_parts'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.product_id, self.product)

    def test_workflow(self):
        rec = self._make()
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_stock_flag(self):
        rec = self._make(vehicle_stock_ok=False, quantity=1.0)
        self.assertFalse(rec.vehicle_stock_ok)
        self.assertTrue(rec.active)
