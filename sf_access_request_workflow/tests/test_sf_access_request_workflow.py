# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfAccessRequestWorkflow(TransactionCase):

    def test_request_creation(self):
        req = self.env['sf.access_request_workflow'].create({
            'requester_id': self.env.user.id,
            'system_name': 'CRM',
            'access_level': 'write',
            'justification': 'Daily account work requires write access.',
        })
        self.assertTrue(req.name)
        self.assertEqual(req.state, 'draft')
        self.assertEqual(req.access_level, 'write')

    def test_access_level_update(self):
        req = self.env['sf.access_request_workflow'].create({
            'requester_id': self.env.user.id,
            'system_name': 'ERP',
            'access_level': 'read',
            'justification': 'Reporting only.',
        })
        req.access_level = 'admin'
        self.assertEqual(req.access_level, 'admin')
