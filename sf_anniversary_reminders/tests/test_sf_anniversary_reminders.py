from odoo.tests import TransactionCase


class TestSfAnniversaryReminders(TransactionCase):

    def setUp(self):
        super().setUp()
        self.employee = self.env['hr.employee'].create({'name': 'Test Employee'})

    def test_create_anniversary(self):
        rec = self.env['sf.anniversary'].create({
            'employee_id': self.employee.id,
            'type': 'anniversary',
            'event_date': '2026-01-15',
            'years': 3,
            'notes': 'Work anniversary',
        })
        self.assertEqual(rec.state, 'tracked')
        self.assertTrue(rec.name)

    def test_action_celebrated(self):
        rec = self.env['sf.anniversary'].create({
            'employee_id': self.employee.id,
            'type': 'birthday',
            'event_date': '2026-05-20',
        })
        rec.action_celebrated()
        self.assertEqual(rec.state, 'celebrated')
