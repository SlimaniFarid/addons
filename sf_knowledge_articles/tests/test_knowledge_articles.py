# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase


class TestKnowledgeArticles(TransactionCase):

    def test_create_and_workflow(self):
        article = self.env['sf.knowledge.article'].create({
            'title': 'How to reset VPN access',
            'category': 'howto',
            'content': '<p>Step by step VPN reset instructions.</p>',
            'review_date': '2026-12-31',
        })
        self.assertTrue(article.name)
        self.assertEqual(article.state, 'draft')
        article.action_review()
        self.assertEqual(article.state, 'review')
        article.action_published()
        self.assertEqual(article.state, 'published')
        article.action_needs_update()
        self.assertEqual(article.state, 'needs_update')
