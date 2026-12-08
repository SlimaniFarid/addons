# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfCustomerPortalPro(TransactionCase):

    def test_portal_config_and_ticket(self):
        config = self.env['portal.config'].create({
            'name': 'Test Portal',
            'custom_domain': 'portal.test.example',
        })
        self.assertTrue(config.name)
        self.assertTrue(config.enable_tickets)
        partner = self.env['res.partner'].create({'name': 'Portal Customer'})
        ticket = self.env['portal.ticket'].create({
            'config_id': config.id,
            'name': 'Cannot download invoice',
            'partner_id': partner.id,
            'category': 'billing',
            'priority': '2',
        })
        self.assertEqual(ticket.state, 'new')
        ticket.write({'state': 'in_progress', 'user_id': self.env.user.id})
        self.assertEqual(ticket.state, 'in_progress')
        self.assertEqual(ticket.sla_status, 'ok')
