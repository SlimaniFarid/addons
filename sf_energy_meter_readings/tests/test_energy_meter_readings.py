# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestEnergyMeterReadings(TransactionCase):
    def test_reading_flow(self):
        rec = self.env['sf.energy.meter.reading'].create({
            'site': 'Plant 1',
            'meter_ref': 'ELEC-001',
            'period_month': '2026-12-01',
            'reading': 15200.0,
            'consumption': 850.0,
            'anomaly': True,
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'recorded')
        rec.action_validated()
        self.assertEqual(rec.state, 'validated')
