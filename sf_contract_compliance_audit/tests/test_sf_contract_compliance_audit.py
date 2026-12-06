from odoo.tests import TransactionCase


class TestSfContractComplianceAudit(TransactionCase):

    def test_create_and_review(self):
        partner = self.env['res.partner'].create({'name': 'Vendor A'})
        rec = self.env['sf.contract.compliance'].create({
            'vendor_id': partner.id,
            'check_type': 'price',
            'result': 'compliant',
        })
        self.assertTrue(rec.name.startswith('CCA/'))
        self.assertEqual(rec.state, 'planned')
        rec.action_in_review()
        self.assertEqual(rec.state, 'in_review')

    def test_report_and_close(self):
        partner = self.env['res.partner'].create({'name': 'Vendor B'})
        rec = self.env['sf.contract.compliance'].create({
            'vendor_id': partner.id,
            'check_type': 'sla',
            'result': 'deviation',
        })
        rec.action_reported()
        self.assertEqual(rec.state, 'reported')
        rec.action_closed()
        self.assertEqual(rec.state, 'closed')
