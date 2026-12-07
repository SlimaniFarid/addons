# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestCustomerOnboarding(TransactionCase):
    def test_onboarding_flow(self):
        template = self.env['sf.cob.template'].create({
            'name': 'Standard Onboarding',
            'step_ids': [(0, 0, {'sequence': 10, 'name': 'Collect documents', 'step_type': 'document'})],
        })
        partner = self.env['res.partner'].create({'name': 'Onboarding Customer'})
        rec = self.env['sf.customer.onboarding'].create({
            'partner_id': partner.id,
            'template_id': template.id,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_start()
        self.assertEqual(rec.state, 'in_progress')
        self.assertEqual(len(rec.task_ids), 1)
        rec.task_ids.action_toggle_done()
        rec.action_complete()
        self.assertEqual(rec.state, 'completed')
        self.assertTrue(rec.completed_date)
