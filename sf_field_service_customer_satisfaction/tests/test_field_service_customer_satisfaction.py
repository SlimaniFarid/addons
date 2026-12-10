# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfFieldServiceCustomerSatisfaction(TransactionCase):

    def setUp(self):
        super().setUp()
        self.partner = self.env['res.partner'].create({'name': 'Service Customer'})

    def _make(self, **kw):
        vals = {
            'partner_id': self.partner.id,
            'service_ref': 'SRV-2026-001',
            'rating': '5',
            'comments': 'Great service.',
        }
        vals.update(kw)
        return self.env['sf.field_service_customer_satisfaction'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.partner_id, self.partner)

    def test_workflow(self):
        rec = self._make(rating='2')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_follow_up_flag(self):
        rec = self._make(rating='1', follow_up_done=True)
        self.assertTrue(rec.follow_up_done)
        self.assertTrue(rec.active)
