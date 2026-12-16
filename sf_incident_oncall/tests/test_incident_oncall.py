# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestIncidentOncall(TransactionCase):
    def test_create_and_submit(self):
        rec = self.env['sf.incident_oncall'].create({
            'incident_type': 'Database outage',
            'l1_user_id': self.env.user.id,
            'l2_user_id': self.env.user.id,
            'escalation_minutes': 15,
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
