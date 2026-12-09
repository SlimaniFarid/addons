# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfExpiryAlertManager(TransactionCase):

    def setUp(self):
        super().setUp()
        self.product = self.env['product.product'].create({'name': 'Perishable Good'})
        self.lot = self.env['stock.lot'].create({
            'name': 'LOT-2026-001',
            'product_id': self.product.id,
        })

    def _make(self, **kw):
        vals = {
            'lot_id': self.lot.id,
            'product_id': self.product.id,
            'expiry_date': '2026-12-31',
            'alert_days': 30,
            'quantity': 120.0,
            'disposition': 'discount',
        }
        vals.update(kw)
        return self.env['sf.expiry.alert'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'open')
        self.assertEqual(rec.lot_id, self.lot)

    def test_workflow_actioned_closed(self):
        rec = self._make()
        rec.action_actioned()
        self.assertEqual(rec.state, 'actioned')
        rec.action_closed()
        self.assertEqual(rec.state, 'closed')

    def test_responsible_and_overdue_fields(self):
        rec = self._make(expiry_date='2020-01-01')
        self.assertEqual(rec.user_id, self.env.user)
        self.assertTrue(rec.active)
        self.assertTrue(rec.is_overdue)
