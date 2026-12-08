# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestDocumentApprovalHybrid(TransactionCase):
    def test_chase_flow(self):
        rec = self.env['sf.doc.approval.chase'].create({
            'document_ref': 'Contract #4821',
            'pending_with_id': self.env.user.id,
            'sent_since': '2026-12-01',
            'days_pending': 7,
            'notes': 'Awaiting legal sign-off',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'open')
        rec.action_reminded()
        self.assertEqual(rec.state, 'reminded')
        rec.escalated = True
        rec.action_escalated()
        self.assertEqual(rec.state, 'escalated')
        rec.action_approved()
        self.assertEqual(rec.state, 'approved')
