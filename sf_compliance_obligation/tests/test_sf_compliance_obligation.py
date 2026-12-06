from odoo.tests import TransactionCase
from odoo import fields


class TestSfComplianceObligation(TransactionCase):

    def test_create_and_submit(self):
        rec = self.env['sf.compliance_obligation'].create({
            'obligation': 'Annual data protection review',
            'regulation': 'GDPR',
            'requirement': 'Review data processing records annually.',
            'deadline': fields.Date.today(),
        })
        self.assertEqual(rec.state, 'draft')
        self.assertTrue(rec.name)
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')

    def test_action_done(self):
        rec = self.env['sf.compliance_obligation'].create({
            'obligation': 'Safety training',
            'regulation': 'ISO 45001',
            'requirement': 'Train staff yearly.',
        })
        rec.action_done()
        self.assertEqual(rec.state, 'done')
