# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfFinancialCovenantMonitor(TransactionCase):

    def _make(self, **kw):
        vals = {
            'lender': 'Bank Alpha',
            'covenant_type': 'debt_ebitda',
            'threshold': 3.0,
            'actual_value': 2.4,
            'test_date': '2026-12-31',
        }
        vals.update(kw)
        return self.env['sf.covenant'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'active')
        self.assertEqual(rec.company_id, self.env.company)

    def test_workflow(self):
        rec = self._make()
        rec.action_compliant()
        self.assertEqual(rec.state, 'compliant')
        rec2 = self._make(lender='Bank Beta', actual_value=4.2)
        rec2.action_breached()
        self.assertEqual(rec2.state, 'breached')
        rec2.action_waived()
        self.assertEqual(rec2.state, 'waived')

    def test_responsible_default(self):
        rec = self._make()
        self.assertTrue(rec.active)
        self.assertEqual(rec.user_id, self.env.user)
