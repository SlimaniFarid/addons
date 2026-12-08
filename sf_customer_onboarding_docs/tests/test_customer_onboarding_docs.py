# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerOnboardingDocs(TransactionCase):
    def test_docreq_flow(self):
        partner = self.env['res.partner'].create({'name': 'Docs Customer'})
        rec = self.env['sf.customer.doc.req'].create({
            'partner_id': partner.id,
            'document_needed': 'Compliance form',
            'needed_for': 'compliance',
            'blocking_order': True,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'requested')
        rec.action_chased()
        self.assertEqual(rec.state, 'chased')
        rec.received = True
        rec.action_received()
        self.assertEqual(rec.state, 'received')
