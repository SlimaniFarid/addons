# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfFieldServiceChecklist(TransactionCase):

    def _make(self, **kw):
        vals = {
            'service_order_ref': 'SO-2026-001',
            'checklist_type': 'pre_work',
            'items': '<p>Check tools and safety gear.</p>',
            'technician_id': self.env.user.id,
        }
        vals.update(kw)
        return self.env['sf.field_service_checklist'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.company_id, self.env.company)

    def test_workflow(self):
        rec = self._make()
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_signature_flag(self):
        rec = self._make(customer_signature=True)
        self.assertTrue(rec.customer_signature)
        self.assertTrue(rec.active)
