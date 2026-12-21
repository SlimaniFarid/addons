# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestInventoryWriteoffRegister(TransactionCase):
    def test_create_and_workflow(self):
        product = self.env['product.product'].create({'name': 'Writeoff Product', 'type': 'consu'})
        rec = self.env['sf.writeoff'].create({
            'product_id': product.id,
            'quantity': 4.0,
            'value': 200.0,
            'reason': 'damage',
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'proposed')
        rec.action_approved()
        self.assertEqual(rec.state, 'approved')
        rec.action_posted()
        self.assertEqual(rec.state, 'posted')
