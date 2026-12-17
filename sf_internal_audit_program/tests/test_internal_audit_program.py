# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase
from odoo import fields

class TestInternalAuditProgram(TransactionCase):
    def test_create_and_workflow(self):
        rec = self.env['sf.internal.audit'].create({
            'audit_title': 'Procurement Process Audit',
            'planned_date': fields.Date.today(),
            'lead_auditor_id': self.env.user.id,
            'findings_count': 2,
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'planned')
        rec.action_in_progress()
        self.assertEqual(rec.state, 'in_progress')
        rec.action_reported()
        self.assertEqual(rec.state, 'reported')
        rec.action_closed()
        self.assertEqual(rec.state, 'closed')
