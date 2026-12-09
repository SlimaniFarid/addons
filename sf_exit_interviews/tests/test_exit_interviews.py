# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestSfExitInterviews(TransactionCase):

    def setUp(self):
        super().setUp()
        self.employee = self.env['hr.employee'].create({'name': 'Leaving Employee'})

    def _make(self, **kw):
        vals = {
            'employee_id': self.employee.id,
            'leaving_date': '2026-12-31',
            'primary_reason': 'career',
            'feedback': '<p>Good team, limited growth path.</p>',
            'actions': 'Review career paths for senior roles.',
        }
        vals.update(kw)
        return self.env['sf.exit.interview'].create(vals)

    def test_creation_defaults(self):
        rec = self._make()
        self.assertTrue(rec.name)
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'scheduled')
        self.assertEqual(rec.primary_reason, 'career')

    def test_workflow_done_shared(self):
        rec = self._make()
        rec.action_done()
        self.assertEqual(rec.state, 'done')
        rec.action_shared()
        self.assertEqual(rec.state, 'shared')

    def test_interviewer_assignment(self):
        rec = self._make(interviewer_id=self.env.user.id, would_return=True)
        self.assertEqual(rec.interviewer_id, self.env.user)
        self.assertTrue(rec.would_return)
        self.assertTrue(rec.active)
