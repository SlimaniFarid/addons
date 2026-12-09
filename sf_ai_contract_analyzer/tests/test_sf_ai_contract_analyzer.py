# -*- coding: utf-8 -*-
import base64
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfAiContractAnalyzer(TransactionCase):

    def _make_attachment(self, name='contract.pdf'):
        return self.env['ir.attachment'].create({
            'name': name,
            'raw': b'%PDF-1.4 test contract content',
        })

    def test_sequences(self):
        att = self._make_attachment()
        doc = self.env['contract.document'].create({
            'name': 'Test Contract',
            'contract_type': 'sales',
            'attachment_id': att.id,
        })
        self.assertTrue(doc.name)
        self.assertEqual(doc.contract_type, 'sales')

    def test_document_workflow(self):
        att = self._make_attachment('contract2.pdf')
        doc = self.env['contract.document'].create({
            'name': 'Test Contract 2',
            'contract_type': 'sales',
            'attachment_id': att.id,
            'state': 'draft',
        })
        self.assertEqual(doc.state, 'draft')
