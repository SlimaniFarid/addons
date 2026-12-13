# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfFirstPieceValidation(TransactionCase):

    def setUp(self):
        super().setUp()
        self.product = self.env['product.product'].create({'name': 'FP Product'})
        self.bom = self.env['mrp.bom'].create({
            'product_tmpl_id': self.product.product_tmpl_id.id,
            'product_qty': 1.0,
            'type': 'normal',
        })
        self.production = self.env['mrp.production'].create({
            'product_id': self.product.id,
            'product_qty': 10.0,
            'bom_id': self.bom.id,
        })

    def _make(self, **kw):
        vals = {
            'production_id': self.production.id,
            'setup_reason': 'new_order',
            'inspector_id': self.env.user.id,
            'measurements': '<p>Diameter 10.00 mm OK</p>',
        }
        vals.update(kw)
        return self.env['sf.first.piece'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'pending')
        self.assertEqual(rec.company_id, self.env.company)

    def test_workflow(self):
        rec = self._make()
        rec.action_passed()
        self.assertEqual(rec.state, 'passed')
        rec2 = self._make(setup_reason='tool_change')
        rec2.action_failed()
        self.assertEqual(rec2.state, 'failed')

    def test_responsible_default(self):
        rec = self._make()
        self.assertTrue(rec.active)
        self.assertEqual(rec.user_id, self.env.user)
