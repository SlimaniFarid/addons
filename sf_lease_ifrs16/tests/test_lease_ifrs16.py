# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase
from odoo import fields


class TestSfLeaseIfrs16(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({'name': 'Test Lessor'})

    def _create_contract(self, **vals):
        data = {
            'display_description': 'Test Office Lease',
            'lessor_id': self.partner.id,
            'asset_category': 'real_estate',
            'start_date': '2026-01-01',
            'term_months': 12,
            'payment_frequency': 'monthly',
            'payment_amount': 1000.0,
            'payment_timing': 'arrears',
            'incremental_borrowing_rate': 6.0,
            'initial_direct_costs': 100.0,
            'incentives_received': 50.0,
            'prepaid_rent': 0.0,
            'restoration_costs': 0.0,
        }
        data.update(vals)
        return self.env['sf.lease.contract'].create(data)

    def test_01_schedule_generation_and_measurement(self):
        contract = self._create_contract()
        self.assertEqual(contract.state, 'draft')
        self.assertGreater(contract.lease_liability_initial, 0.0)
        # ROU = liability + direct costs + prepaid + restoration - incentives
        expected_rou = round(
            contract.lease_liability_initial + 100.0 + 0.0 + 0.0 - 50.0, 2)
        self.assertAlmostEqual(contract.rou_asset_initial, expected_rou, places=2)
        self.assertGreater(contract.monthly_depreciation, 0.0)

        contract.action_generate_schedule()
        self.assertEqual(len(contract.payment_line_ids), 12)
        first = contract.payment_line_ids.sorted('sequence')[0]
        last = contract.payment_line_ids.sorted('sequence')[-1]
        self.assertAlmostEqual(first.opening_liability, contract.lease_liability_initial, places=2)
        self.assertAlmostEqual(last.closing_liability, 0.0, places=0)
        # principal + interest = payment
        for line in contract.payment_line_ids:
            self.assertAlmostEqual(line.principal + line.interest, line.payment_amount, places=2)

        contract.action_activate()
        self.assertEqual(contract.state, 'active')

    def test_02_exempt_lease(self):
        contract = self._create_contract(short_term_exemption=True, term_months=12)
        self.assertTrue(contract.is_exempt)
        self.assertEqual(contract.lease_liability_initial, 0.0)
        self.assertEqual(contract.rou_asset_initial, 0.0)
        contract.action_generate_schedule()
        self.assertEqual(len(contract.payment_line_ids), 12)
        for line in contract.payment_line_ids:
            self.assertEqual(line.interest, 0.0)
            self.assertEqual(line.closing_liability, 0.0)

    def test_03_modification_remeasure(self):
        contract = self._create_contract()
        contract.action_activate()
        self.assertEqual(contract.state, 'active')
        mod = self.env['sf.lease.modification'].create({
            'contract_id': contract.id,
            'mod_type': 'modification',
            'effective_date': '2026-06-01',
            'reason': 'Rent increase',
            'new_payment_amount': 1200.0,
        })
        mod.action_apply()
        self.assertEqual(mod.state, 'applied')
        self.assertEqual(contract.state, 'modified')
        self.assertEqual(contract.payment_amount, 1200.0)
        self.assertTrue(contract.payment_line_ids)
        self.assertGreater(mod.remeasured_liability, 0.0)
