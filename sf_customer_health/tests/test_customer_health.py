# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerHealth(TransactionCase):
    def test_health_refresh(self):
        partner = self.env['res.partner'].create({'name': 'Health Customer', 'customer_rank': 1})
        rec = self.env['sf.customer.health'].create({'partner_id': partner.id})
        self.assertTrue(rec.name and rec.name != 'New')
        rec.action_refresh()
        self.assertIsNotNone(rec.refreshed_at)
        self.assertIn(rec.risk, ('healthy', 'watch', 'at_risk', 'churn'))
