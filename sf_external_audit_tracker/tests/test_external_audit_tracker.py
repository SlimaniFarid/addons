# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfExternalAuditTracker(TransactionCase):

    def _make(self, **kw):
        vals = {
            'audit_ref': 'AUD-2026-001',
            'finding': 'Access control gap in supplier master data.',
            'severity': 'major',
            'owner_id': self.env.user.id,
            'due_date': '2026-12-31',
        }
        vals.update(kw)
        return self.env['sf.audit.finding'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'open')
        self.assertEqual(rec.company_id, self.env.company)

    def test_workflow(self):
        rec = self._make()
        rec.action_in_remediation()
        self.assertEqual(rec.state, 'in_remediation')
        rec.action_pending_verification()
        self.assertEqual(rec.state, 'pending_verification')
        rec.action_closed()
        self.assertEqual(rec.state, 'closed')

    def test_overdue_and_active(self):
        rec = self._make(due_date='2020-01-01')
        self.assertTrue(rec.active)
        self.assertTrue(rec.is_overdue)
        rec.action_closed()
        rec._boost_is_overdue()
        self.assertFalse(rec.is_overdue)
