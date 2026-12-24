# -*- coding: utf-8 -*-
from datetime import date

from dateutil.relativedelta import relativedelta

from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfManagementReporting(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = cls.env['res.users'].create({
            'name': 'Mgmt Reporting User',
            'login': 'sf_mgmt_reporting_test_user',
            'email': 'sf_mgmt_reporting_test@example.com',
        })
        today = date.today().replace(day=1)
        cls.period_start = today
        cls.period_end = today + relativedelta(months=1, days=-1)

    def _create_report(self, **vals):
        payload = {
            'period_start': self.period_start,
            'period_end': self.period_end,
            'user_id': self.user.id,
            'deadline': self.period_end,
        }
        payload.update(vals)
        return self.env['sf.mgmt.report'].create(payload)

    def test_01_create_sequence_defaults_and_overdue(self):
        rec = self._create_report()
        self.assertTrue(rec.name.startswith('MRP/'))
        self.assertEqual(rec.state, 'draft')
        self.assertEqual(rec.company_id, self.env.company)
        self.assertEqual(rec.user_id, self.user)
        self.assertTrue(rec.active)
        self.assertEqual(rec.deadline, self.period_end)
        # overdue when deadline in past and not final
        rec.deadline = date.today() - relativedelta(days=1)
        rec._compute_is_overdue()
        self.assertTrue(rec.is_overdue)
        rec.action_compute()
        rec.action_finalize()
        rec._compute_is_overdue()
        self.assertFalse(rec.is_overdue)

    def test_02_compute_finalize_and_kpis(self):
        rec = self._create_report()
        self.env['sf.mgmt.report.kpi'].create({
            'report_id': rec.id,
            'name': 'Revenue KPI',
            'value': 1200.0,
            'previous_value': 1000.0,
            'comment': 'Growth from new contracts',
        })
        self.assertEqual(len(rec.line_ids), 1)
        self.assertAlmostEqual(rec.line_ids[0].delta_percent, 20.0, places=2)

        rec.action_compute()
        self.assertEqual(rec.state, 'computed')
        self.assertEqual(rec.invoice_count, 0)
        self.assertEqual(rec.revenue, 0.0)
        self.assertEqual(rec.costs, 0.0)
        self.assertEqual(rec.gross_margin, 0.0)
        self.assertEqual(rec.margin_percent, 0.0)
        self.assertEqual(rec.prev_revenue, 0.0)
        self.assertEqual(rec.revenue_delta_percent, 0.0)

        rec.action_finalize()
        self.assertEqual(rec.state, 'final')

    def test_03_refresh_business_posts_chatter(self):
        rec = self._create_report()
        before = len(rec.message_ids)
        rec.action_refresh_business()
        self.assertGreater(len(rec.message_ids), before)
