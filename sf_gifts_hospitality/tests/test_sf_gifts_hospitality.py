# -*- coding: utf-8 -*-
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfGiftsHospitality(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({'name': 'Gift Counterparty'})

    def _set_threshold(self, value):
        ICP = self.env['ir.config_parameter'].sudo()
        key = 'sf_gifts_hospitality.approval_threshold'
        if hasattr(ICP, 'set_param'):
            ICP.set_param(key, str(value))
        else:
            rec = ICP.search([('key','=',key)], limit=1)
            if rec:
                rec.write({'value': str(value)})
            else:
                ICP.create({'key': key, 'value': str(value)})

    def _create_gift(self, value=30.0, **kw):
        vals = {
            'direction': 'received',
            'counterparty_id': self.partner.id,
            'category': 'gift',
            'description': 'Business gift',
            'estimated_value': value,
        }
        vals.update(kw)
        return self.env['sf.gift.hospitality'].create(vals)

    def test_sequence_and_defaults(self):
        gift = self._create_gift()
        self.assertTrue(gift.name)
        self.assertTrue(gift.name.startswith('GFT-'))
        self.assertEqual(gift.state, 'draft')

    def test_below_threshold_auto_approved(self):
        self._set_threshold('100.0')
        gift = self._create_gift(value=30.0)
        gift.action_submit()
        self.assertEqual(gift.state, 'approved')

    def test_above_threshold_requires_approval(self):
        self._set_threshold('10.0')
        gift = self._create_gift(value=100.0)
        gift.action_submit()
        self.assertEqual(gift.state, 'submitted')

    def test_state_write_guard(self):
        gift = self._create_gift()
        with self.assertRaises(UserError):
            gift.write({'state': 'approved'})

    def test_resubmit_after_reject(self):
        self._set_threshold('10.0')
        gift = self._create_gift(value=100.0)
        gift.action_submit()
        manager = self.env['res.users'].create({
            'name': 'Gift Manager',
            'login': 'gift_mgr_%s' % gift.id,
            'group_ids': [(6, 0, [self.env.ref('sf_gifts_hospitality.group_sf_gifts_hospitality_manager').id])],
        }) if 'group_ids' in self.env['res.users']._fields else self.env['res.users'].create({
            'name': 'Gift Manager',
            'login': 'gift_mgr_%s' % gift.id,
            'groups_id': [(6, 0, [self.env.ref('sf_gifts_hospitality.group_sf_gifts_hospitality_manager').id])],
        })
        gift.with_user(manager).action_reject()
        self.assertEqual(gift.state, 'rejected')
        gift.action_resubmit()
        self.assertEqual(gift.state, 'submitted')
