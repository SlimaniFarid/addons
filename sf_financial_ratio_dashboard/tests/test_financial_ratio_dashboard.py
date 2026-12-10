# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfFinancialRatioDashboard(TransactionCase):

    def _make(self, **kw):
        vals = {
            'period_label': '2026-Q4',
            'total_assets': 100000.0,
            'total_liabilities': 40000.0,
            'revenue': 250000.0,
            'net_income': 35000.0,
            'current_ratio': 1.8,
            'debt_ratio': 0.4,
        }
        vals.update(kw)
        return self.env['sf.financial_ratio_dashboard'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.company_id, self.env.company)

    def test_values(self):
        rec = self._make(period_label='2026-Q3', current_ratio=2.1)
        self.assertEqual(rec.period_label, '2026-Q3')
        self.assertAlmostEqual(rec.current_ratio, 2.1)
        self.assertAlmostEqual(rec.debt_ratio, 0.4)

    def test_responsible_default(self):
        rec = self._make()
        self.assertTrue(rec.active)
        self.assertEqual(rec.user_id, self.env.user)
