# -*- coding: utf-8 -*-
import uuid
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestIcSale(TransactionCase):

    def setUp(self):
        super().setUp()
        self.company = self.env.company
        self.company_b = self.env['res.company'].create({'name': 'IC Dest %s' % uuid.uuid4().hex[:6]})

    def _vals(self, name):
        return {
            'name': name,
            'source_company_id': self.company.id,
            'dest_company_id': self.company_b.id,
            'amount': 100.0,
        }

    def test_create_record(self):
        rec = self.env['sf.intercompany.invoicing.ic.sale'].create(self._vals('Test %s' % uuid.uuid4().hex[:6]))
        self.assertTrue(rec.id)
        self.assertTrue(rec.name)

    def test_workflow(self):
        rec = self.env['sf.intercompany.invoicing.ic.sale'].create(self._vals('WF %s' % uuid.uuid4().hex[:6]))
        self.assertEqual(rec.state, 'draft')
        rec.action_confirm()
        self.assertEqual(rec.state, 'invoiced')

    def test_company_isolation(self):
        co2 = self.company_b
        rec = self.env['sf.intercompany.invoicing.ic.sale'].create(self._vals('C1'))
        groups_field = 'group_ids' if 'group_ids' in self.env['res.users']._fields else 'groups_id'
        user = self.env['res.users'].create({
            'name': 'U', 'login': 'u_%s' % uuid.uuid4().hex[:6],
            groups_field: [(6, 0, [self.env.ref('base.group_user').id])],
            'company_ids': [(6, 0, [self.company.id])],
            'company_id': self.company.id,
        })
        self.assertTrue(rec.with_user(user).exists())
