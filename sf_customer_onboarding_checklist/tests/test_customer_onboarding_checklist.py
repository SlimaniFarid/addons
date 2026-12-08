# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerOnboardingChecklist(TransactionCase):
    def test_checklist_flow(self):
        partner = self.env['res.partner'].create({'name': 'Checklist Customer'})
        rec = self.env['sf.customer_onboarding_checklist'].create({
            'partner_id': partner.id,
            'checklist_item': 'Collect signed contract',
            'step_type': 'document',
            'owner_id': self.env.user.id,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.completed = True
        rec.action_done()
        self.assertEqual(rec.state, 'done')
        self.assertTrue(rec.completed)
