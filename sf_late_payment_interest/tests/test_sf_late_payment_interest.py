# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase
from odoo import fields, Command


class TestSfLatePaymentInterest(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.partner = cls.env['res.partner'].create({'name': 'Late Interest Test Partner'})

    def _create_posted_overdue_invoice(self):
        """Create a posted overdue customer invoice; return None if accounting setup is unavailable."""
        company = self.company
        account_income = self.env['account.account'].search([
            ('account_type', '=', 'income'),
            ('company_ids', 'in', [company.id]),
        ], limit=1)
        if not account_income:
            account_income = self.env['account.account'].search([
                ('account_type', '=', 'income'),
            ], limit=1)
        sale_journal = self.env['account.journal'].search([
            ('type', '=', 'sale'),
            ('company_id', '=', company.id),
        ], limit=1)
        if not account_income or not sale_journal:
            return None
        move_vals = {
            'move_type': 'out_invoice',
            'partner_id': self.partner.id,
            'company_id': company.id,
            'journal_id': sale_journal.id,
            'invoice_date': fields.Date.add(fields.Date.today(), days=-120),
            'invoice_date_due': fields.Date.add(fields.Date.today(), days=-90),
            'invoice_line_ids': [Command.create({
                'name': 'Test service',
                'quantity': 1,
                'price_unit': 1000.0,
                'account_id': account_income.id,
            })],
        }
        move = self.env['account.move'].create(move_vals)
        move.action_post()
        return move

    def test_01_create_and_sequence(self):
        rec = self.env['sf.late.interest'].create({
            'rate_percent': 5.0,
            'grace_days': 30,
            'as_of_date': fields.Date.today(),
            'company_id': self.company.id,
        })
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertTrue(rec.user_id)

    def test_02_compute_no_overdue_invoices(self):
        rec = self.env['sf.late.interest'].create({
            'rate_percent': 8.0,
            'grace_days': 15,
            'as_of_date': fields.Date.today(),
            'company_id': self.company.id,
        })
        rec.action_computed()
        self.assertEqual(rec.state, 'computed')
        self.assertEqual(rec.invoice_count, 0)
        self.assertAlmostEqual(rec.total_interest, 0.0, places=2)

    def test_03_compute_with_overdue_invoice(self):
        move = self._create_posted_overdue_invoice()
        if not move:
            self.skipTest('No sale journal/account available in this test database')
        self.assertEqual(move.state, 'posted')
        self.assertGreater(move.amount_residual, 0)

        rec = self.env['sf.late.interest'].create({
            'rate_percent': 10.0,
            'grace_days': 30,
            'as_of_date': fields.Date.today(),
            'company_id': self.company.id,
        })
        rec.action_computed()
        self.assertEqual(rec.state, 'computed')
        self.assertGreaterEqual(rec.invoice_count, 1)
        self.assertGreater(rec.total_interest, 0.0)

    def test_04_workflow_invoiced_and_reset(self):
        rec = self.env['sf.late.interest'].create({
            'rate_percent': 5.0,
            'grace_days': 30,
            'as_of_date': fields.Date.today(),
            'company_id': self.company.id,
        })
        rec.action_computed()
        self.assertEqual(rec.state, 'computed')
        rec.action_invoiced()
        self.assertEqual(rec.state, 'invoiced')
        rec.action_reset_draft()
        self.assertEqual(rec.state, 'draft')
