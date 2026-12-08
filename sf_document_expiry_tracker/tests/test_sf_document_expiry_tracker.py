# -*- coding: utf-8 -*-
import uuid
from datetime import date, timedelta

from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestEmployeeDocument(TransactionCase):

    def setUp(self):
        super().setUp()
        self.company = self.env.company
        self._groups_field = 'group_ids' if 'group_ids' in self.env['res.users']._fields else 'groups_id'
        self.employee = self.env['hr.employee'].create({'name': 'Doc Employee'})

    def _create_doc(self, name=None, company=None, **kw):
        vals = {
            'employee_id': self.employee.id,
            'doc_type': 'passport',
            'expiry_date': date.today() + timedelta(days=365),
        }
        if name:
            vals['name'] = name
        if company:
            vals['company_id'] = company.id
        vals.update(kw)
        rec = self.env['sf.document.expiry.tracker.employee.document']
        if company:
            rec = rec.with_company(company)
        return rec.create(vals)

    def test_create_record(self):
        rec = self._create_doc()
        self.assertTrue(rec.id)
        self.assertTrue(rec.name)
        self.assertTrue(rec.name.startswith('DOC-'))

    def test_workflow(self):
        rec = self._create_doc()
        self.assertEqual(rec.state, 'valid')
        rec.write({'state': 'expiring_soon'})
        self.assertEqual(rec.state, 'expiring_soon')
        rec.write({'state': 'expired'})
        self.assertEqual(rec.state, 'expired')

    def test_company_isolation(self):
        co2 = self.env['res.company'].create({'name': 'Co Test'})
        r1 = self._create_doc()
        r2 = self._create_doc(company=co2)
        user = self.env['res.users'].create({
            'name': 'U', 'login': 'u_%s' % uuid.uuid4().hex[:6],
            'email': 'u%s@example.com' % uuid.uuid4().hex[:6],
            self._groups_field: [(6, 0, [self.env.ref('sf_document_expiry_tracker.group_document_expiry_tracker_user').id])],
            'company_ids': [(6, 0, [self.company.id])],
        })
        self.assertTrue(self.env['sf.document.expiry.tracker.employee.document'].with_user(user).search([('id', '=', r1.id)]))
        from odoo import release as _odoo_release
        if _odoo_release.version_info[0] < 20:
            self.assertFalse(self.env['sf.document.expiry.tracker.employee.document'].with_user(user).search([('id', '=', r2.id)]))
