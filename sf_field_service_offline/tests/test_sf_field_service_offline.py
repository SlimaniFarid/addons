# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfFieldServiceOffline(TransactionCase):

    def setUp(self):
        super().setUp()
        self.user = self.env.user
        self.project = self.env['project.project'].create({'name': 'Field Service'})
        self.task = self.env['project.task'].create({
            'name': 'Work Order 1',
            'project_id': self.project.id,
        })

    def test_technician_create_and_sync(self):
        tech = self.env['fsoffline.technician'].create({
            'user_id': self.user.id,
            'device_id': 'DEV-001',
            'device_model': 'Tablet X',
            'device_os': 'Android 14',
        })
        self.assertEqual(tech.sync_status, 'never')
        tech.action_sync_now()
        self.assertEqual(tech.sync_status, 'ok')
        self.assertTrue(tech.last_sync)

    def test_sync_log_and_cache(self):
        tech = self.env['fsoffline.technician'].create({
            'user_id': self.user.id,
            'device_id': 'DEV-002',
        })
        log = self.env['fsoffline.sync.log'].create({
            'technician_id': tech.id,
            'direction': 'push',
            'state': 'success',
            'records_pushed': 3,
        })
        cache = self.env['fsoffline.workorder.cache'].create({
            'technician_id': tech.id,
            'workorder_id': self.task.id,
            'cached_data': '{"status": "open"}',
            'is_dirty': True,
            'local_version': 1,
            'server_version': 1,
        })
        self.assertEqual(log.state, 'success')
        self.assertTrue(cache.is_dirty)
        tech.action_reset_cache()
        self.assertEqual(tech.workorder_count, 0)
