# -*- coding: utf-8 -*-
from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.tests import TransactionCase


class TestSfKycAml(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({'name': 'KYC Test Partner'})

    def test_create_and_sequence(self):
        rec = self.env['sf.kyc.file'].create({
            'partner_id': self.partner.id,
            'file_type': 'customer',
            'risk_rating': 'medium',
        })
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'pending')
        self.assertEqual(rec.user_id, self.env.user)
        self.assertTrue(rec.active)

    def test_approve_sets_review_dates(self):
        rec = self.env['sf.kyc.file'].create({
            'partner_id': self.partner.id,
            'file_type': 'vendor',
            'review_frequency_months': 12,
        })
        rec.action_approve()
        self.assertEqual(rec.state, 'approved')
        self.assertTrue(rec.last_review_date)
        self.assertEqual(
            rec.next_review_date,
            rec.last_review_date + relativedelta(months=12),
        )
        self.assertFalse(rec.review_overdue)

    def test_reject_and_expire(self):
        rec = self.env['sf.kyc.file'].create({
            'partner_id': self.partner.id,
            'file_type': 'customer',
        })
        rec.action_reject()
        self.assertEqual(rec.state, 'rejected')

        rec2 = self.env['sf.kyc.file'].create({
            'partner_id': self.partner.id,
            'file_type': 'customer',
        })
        rec2.action_approve()
        rec2.action_expire()
        self.assertEqual(rec2.state, 'expired')

    def test_screening_and_overdue(self):
        old_date = fields.Date.today() - relativedelta(months=14)
        rec = self.env['sf.kyc.file'].create({
            'partner_id': self.partner.id,
            'file_type': 'ubo',
            'review_frequency_months': 12,
            'last_review_date': old_date,
            'state': 'approved',
        })
        self.assertTrue(rec.next_review_date)
        self.assertTrue(rec.review_overdue)
        self.assertTrue(rec.is_overdue)

        rec.action_run_screening()
        self.assertEqual(rec.screening_date, fields.Date.today())
