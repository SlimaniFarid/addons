# -*- coding: utf-8 -*-
from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase


class TestSfFacilityManagement(TransactionCase):

    def setUp(self):
        super().setUp()
        self.site = self.env['sf.facility.site'].create({
            'name': 'Main Campus',
            'address': '1 Industrial Avenue',
            'surface_m2': 1200.0,
            'owner_type': 'leased',
        })
        self.room = self.env['sf.facility.room'].create({
            'name': 'Meeting Room A',
            'site_id': self.site.id,
            'room_type': 'meeting',
            'capacity': 12,
            'floor': '1',
        })

    def test_site_room_creation(self):
        self.assertEqual(self.site.room_count, 1)
        self.assertEqual(self.room.company_id, self.site.company_id)
        self.assertTrue(self.site.active)

    def test_booking_create_and_conflict(self):
        booking = self.env['sf.facility.booking'].create({
            'room_id': self.room.id,
            'purpose': 'Weekly ops review',
            'start': '2026-12-10 09:00:00',
            'end': '2026-12-10 10:00:00',
            'attendees': 8,
        })
        self.assertTrue(booking.name)
        self.assertNotEqual(booking.name, 'New')
        self.assertEqual(booking.state, 'booked')
        with self.assertRaises(ValidationError):
            self.env['sf.facility.booking'].create({
                'room_id': self.room.id,
                'purpose': 'Conflicting meeting',
                'start': '2026-12-10 09:30:00',
                'end': '2026-12-10 10:30:00',
            })

    def test_booking_time_validation(self):
        with self.assertRaises(ValidationError):
            self.env['sf.facility.booking'].create({
                'room_id': self.room.id,
                'purpose': 'Bad range',
                'start': '2026-12-10 11:00:00',
                'end': '2026-12-10 10:00:00',
            })
