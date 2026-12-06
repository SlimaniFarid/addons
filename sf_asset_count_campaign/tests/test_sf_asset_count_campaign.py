from odoo.tests import TransactionCase


class TestSfAssetCountCampaign(TransactionCase):

    def test_create_and_counting(self):
        rec = self.env['sf.asset.count'].create({
            'location': 'Main Warehouse',
            'assets_expected': 10,
            'assets_found': 9,
            'missing_count': 1,
        })
        self.assertEqual(rec.state, 'draft')
        self.assertTrue(rec.name.startswith('ACN/'))
        rec.action_counting()
        self.assertEqual(rec.state, 'counting')

    def test_action_reconciled(self):
        rec = self.env['sf.asset.count'].create({
            'location': 'Office',
            'assets_expected': 5,
            'assets_found': 5,
            'missing_count': 0,
        })
        rec.action_reconciled()
        self.assertEqual(rec.state, 'reconciled')
