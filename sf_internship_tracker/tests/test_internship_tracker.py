# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase
from odoo import fields

class TestInternshipTracker(TransactionCase):
    def test_create_and_workflow(self):
        rec = self.env['sf.internship_tracker'].create({
            'intern_name': 'Amine B.',
            'school': 'University of Algiers',
            'start_date': fields.Date.today(),
            'end_date': fields.Date.today(),
        })
        self.assertTrue(rec.name)
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
