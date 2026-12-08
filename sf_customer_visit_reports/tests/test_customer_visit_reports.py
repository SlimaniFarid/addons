# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerVisitReports(TransactionCase):
    def test_visit_flow(self):
        partner = self.env['res.partner'].create({'name': 'Visit Customer'})
        rec = self.env['sf.visit.report'].create({
            'partner_id': partner.id,
            'visit_date': '2026-12-01',
            'visited_by_id': self.env.user.id,
            'agenda': 'Quarterly review',
            'findings': '<p>Strong pipeline</p>',
            'opportunities': '<p>New product line</p>',
            'next_steps': 'Send proposal',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_acknowledged()
        self.assertEqual(rec.state, 'acknowledged')
