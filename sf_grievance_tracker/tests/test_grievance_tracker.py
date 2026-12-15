# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase

class TestGrievanceTracker(TransactionCase):
    def setUp(self):
        super().setUp()
        self.employee = self.env['hr.employee'].create({'name': 'Grievance Employee'})

    def _make(self, **kw):
        vals = {
            'employee_id': self.employee.id,
            'grievance_type': 'harassment',
            'severity': 'high',
        }
        vals.update(kw)
        return self.env['sf.grievance_tracker'].create(vals)

    def test_create_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        self.assertTrue(rec.active)

    def test_workflow(self):
        rec = self._make()
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_refresh_business(self):
        rec = self._make()
        rec.action_refresh_business()
        self.assertTrue(rec.message_ids)
