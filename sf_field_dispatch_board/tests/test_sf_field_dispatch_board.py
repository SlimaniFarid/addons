# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged
from odoo.exceptions import UserError


@tagged('post_install', '-at_install')
class TestDispatchTicket(TransactionCase):

    def setUp(self):
        super().setUp()
        self.partner = self.env['res.partner'].create({'name': 'Field Customer'})

    def _make(self, **kw):
        vals = {
            'name': 'Dispatch 001',
            'partner_id': self.partner.id,
            'priority': 'high',
            'scheduled_date': '2026-12-15',
        }
        vals.update(kw)
        return self.env['sf.field.dispatch.board.dispatch.ticket'].create(vals)

    def test_create_record(self):
        rec = self._make()
        self.assertTrue(rec.id)
        self.assertEqual(rec.state, 'new')
        self.assertEqual(rec.partner_id, self.partner)

    def test_workflow_confirm_and_cancel(self):
        rec = self._make(name='Dispatch 002')
        rec.action_confirm()
        self.assertEqual(rec.state, 'assigned')
        rec.action_cancel()
        self.assertEqual(rec.state, 'cancelled')
        with self.assertRaises(UserError):
            rec.action_confirm()

    def test_sequence_name_default(self):
        rec = self.env['sf.field.dispatch.board.dispatch.ticket'].create({
            'partner_id': self.partner.id,
        })
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
