# -*- coding: utf-8 -*-
import uuid

from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestLeadScoringAi(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.lead = cls.env['crm.lead'].create({
            'name': 'Test Lead %s' % uuid.uuid4().hex[:6],
            'type': 'lead',
        })

    def test_scoring_rule_workflow(self):
        rule = self.env['sf.lead.scoring.ai.scoring.rule'].create({
            'name': 'Rule %s' % uuid.uuid4().hex[:6],
            'field_name': 'probability',
            'operator': 'gt',
            'score_value': 20,
        })
        self.assertTrue(rule.id)
        self.assertEqual(rule.state, 'draft')
        rule.action_confirm()
        self.assertEqual(rule.state, 'confirmed')
        rule.action_cancel()
        self.assertEqual(rule.state, 'cancelled')
        rule.action_reset_draft()
        self.assertEqual(rule.state, 'draft')

    def test_lead_score_flow(self):
        score = self.env['sf.lead.scoring.ai.lead.score'].create({
            'lead_id': self.lead.id,
            'total_score': 75.0,
            'grade': 'B',
        })
        self.assertTrue(score.id)
        self.assertTrue(score.name and score.name != 'New')
        self.assertEqual(score.state, 'draft')
        score.action_score()
        self.assertEqual(score.state, 'scored')
        self.assertTrue(score.scored_date)
        score.action_qualify()
        self.assertEqual(score.state, 'qualified')
        score.action_reset_draft()
        self.assertEqual(score.state, 'draft')
        score.action_disqualify()
        self.assertEqual(score.state, 'disqualified')

    def test_refresh_business(self):
        score = self.env['sf.lead.scoring.ai.lead.score'].create({
            'lead_id': self.lead.id,
            'total_score': 10.0,
            'grade': 'D',
        })
        res = score.action_refresh_business()
        self.assertTrue(res)
