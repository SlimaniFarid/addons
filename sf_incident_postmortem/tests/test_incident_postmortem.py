# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestIncidentPostmortem(TransactionCase):
    def test_create_and_workflow(self):
        rec = self.env['sf.incident'].create({
            'title': 'API outage',
            'severity': 's2',
            'category': 'it',
            'commander_id': self.env.user.id,
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'open')
        rec.action_identify_cause()
        self.assertEqual(rec.state, 'identified')
        rec.action_start_actions()
        self.assertEqual(rec.state, 'actions')
        rec.action_close()
        self.assertEqual(rec.state, 'closed')
