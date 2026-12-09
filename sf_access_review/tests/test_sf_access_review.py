# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfAccessReview(TransactionCase):

    def test_campaign_creation(self):
        camp = self.env['sf.access.campaign'].create({
            'name': 'Q1 Access Review',
            'scope': 'all',
            'due_date': '2026-03-31',
        })
        self.assertTrue(camp.name)
        self.assertEqual(camp.state, 'draft')
        self.assertEqual(camp.scope, 'all')

    def test_campaign_scope_admins(self):
        camp = self.env['sf.access.campaign'].create({
            'name': 'Privileged Review',
            'scope': 'admins',
            'due_date': '2026-06-30',
        })
        self.assertEqual(camp.scope, 'admins')
