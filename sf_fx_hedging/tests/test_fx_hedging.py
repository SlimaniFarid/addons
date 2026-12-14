# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase
from odoo import fields

class TestFxHedging(TransactionCase):
    def setUp(self):
        super().setUp()
        self.company = self.env.company
        self.currency = self.env['res.currency'].search([('id','!=', self.company.currency_id.id)], limit=1)
        if not self.currency:
            self.currency = self.env['res.currency'].create({'name':'TST','symbol':'T','rounding':0.01})

    def test_exposure_create_compute(self):
        exp = self.env['sf.fx.exposure'].create({'snapshot_date': fields.Date.today()})
        self.assertTrue(exp.name)
        exp.action_compute()
        self.assertEqual(exp.state, 'computed')

    def test_hedge_workflow(self):
        hedge = self.env['sf.fx.hedge'].create({
            'currency_id': self.currency.id,
            'direction': 'buy',
            'notional': 10000.0,
            'strike_rate': 1.1,
            'trade_date': fields.Date.today(),
            'value_date': fields.Date.today(),
        })
        self.assertTrue(hedge.name)
        self.assertEqual(hedge.state, 'draft')
        hedge.action_activate()
        self.assertEqual(hedge.state, 'active')
        hedge.action_cancel()
        self.assertEqual(hedge.state, 'cancelled')

    def test_hedge_settle(self):
        hedge = self.env['sf.fx.hedge'].create({
            'currency_id': self.currency.id,
            'direction': 'sell',
            'notional': 5000.0,
            'strike_rate': 1.2,
            'trade_date': fields.Date.today(),
            'value_date': fields.Date.today(),
        })
        hedge.action_activate()
        hedge.action_settle()
        self.assertEqual(hedge.state, 'settled')
        self.assertTrue(hedge.settlement_date)
