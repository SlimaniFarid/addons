# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

@tagged('post_install', '-at_install')
class TestProjectLessonsLearned(TransactionCase):
    def test_lesson_flow(self):
        rec = self.env['sf.project_lessons_learned'].create({
            'project_name': 'Website Redesign',
            'phase': 'Delivery',
            'went_well': '<p>Clear scope and weekly demos</p>',
            'to_improve': '<p>Earlier stakeholder reviews</p>',
            'recommendations': '<p>Book review slots at kickoff</p>',
        })
        self.assertTrue(rec.name and rec.name != 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_submitted()
        self.assertEqual(rec.state, 'submitted')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
