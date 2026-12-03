# -*- coding: utf-8 -*-
import base64
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfAiDocIntelligence(TransactionCase):

    def setUp(self):
        super().setUp()
        self.provider = self.env['docintel.provider'].create({
            'name': 'Test Provider',
            'provider_type': 'openai',
            'api_key': 'test-key',
        })
        self.attachment = self.env['ir.attachment'].create({
            'name': 'test.pdf',
            'datas': base64.b64encode(b'%PDF-1.4 test').decode(),
            'mimetype': 'application/pdf',
        })

    def test_document_creation(self):
        doc = self.env['docintel.document'].create({
            'name': 'DIN-00001',
            'provider_id': self.provider.id,
            'attachment_id': self.attachment.id,
        })
        self.assertEqual(doc.state, 'draft')
        self.assertTrue(doc.name)

    def test_document_workflow(self):
        doc = self.env['docintel.document'].create({
            'name': 'Test Document',
            'provider_id': self.provider.id,
            'attachment_id': self.attachment.id,
            'state': 'draft',
        })
        self.assertEqual(doc.state, 'draft')
