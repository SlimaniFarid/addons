# -*- coding: utf-8 -*-
from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSfLoadPlanning(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.partner = cls.env['res.partner'].create({'name': 'Carrier Partner'})
        cls.customer = cls.env['res.partner'].create({'name': 'Customer Stop'})
        cls.warehouse = cls.env['stock.warehouse'].search([('company_id', '=', cls.company.id)], limit=1)
        cls.picking_type = cls.env['stock.picking.type'].search([
            ('code', '=', 'outgoing'),
            ('warehouse_id', '=', cls.warehouse.id),
        ], limit=1)
        cls.product = cls.env['product.product'].create({
            'name': 'Load Product',
            'type': 'consu',
            'weight': 2.0,
            'volume': 0.5,
        })
        move_field = 'move_ids_without_package' if 'move_ids_without_package' in cls.env['stock.picking']._fields else 'move_ids'
        move_uom_field = next((f for f in ('product_uom', 'product_uom_id', 'uom_id') if f in cls.env['stock.move']._fields), 'product_uom')
        qty_field = 'product_uom_qty' if 'product_uom_qty' in cls.env['stock.move']._fields else 'quantity'
        move_vals = {
            'product_id': cls.product.id,
            qty_field: 3.0,
            move_uom_field: cls.product.uom_id.id,
            'location_id': cls.picking_type.default_location_src_id.id,
            'location_dest_id': cls.picking_type.default_location_dest_id.id,
        }
        cls.picking = cls.env['stock.picking'].create({
            'picking_type_id': cls.picking_type.id,
            'location_id': cls.picking_type.default_location_src_id.id,
            'location_dest_id': cls.picking_type.default_location_dest_id.id,
            'partner_id': cls.customer.id,
            move_field: [(0, 0, move_vals)],
        })
        cls.group_field = 'group_ids' if 'group_ids' in cls.env['res.users']._fields else 'groups_id'
        cls.group_user = cls.env.ref('sf_load_planning.group_sf_load_user')

    def _create_load(self, **vals):
        data = {
            'carrier_id': self.partner.id,
            'vehicle_ref': 'TRUCK-01',
            'warehouse_id': self.warehouse.id,
            'departure_date': fields.Datetime.now(),
            'max_weight_kg': 100.0,
            'max_volume_m3': 10.0,
            'max_pallets': 10,
        }
        data.update(vals)
        return self.env['sf.load.plan'].create(data)

    def test_sequence_and_workflow(self):
        load = self._create_load()
        self.assertTrue(load.name.startswith('LOAD/'))
        self.assertEqual(load.state, 'draft')
        load.write({'line_ids': [(0, 0, {
            'picking_id': self.picking.id,
            'pallet_count': 2,
        })]})
        load.action_plan()
        self.assertEqual(load.state, 'planned')
        load.action_loaded()
        self.assertEqual(load.state, 'loaded')
        load.action_depart()
        self.assertEqual(load.state, 'departed')
        load.action_complete()
        self.assertEqual(load.state, 'completed')

    def test_capacity_computation_and_overload_block(self):
        load = self._create_load(max_weight_kg=1.0, max_volume_m3=10.0, max_pallets=10)
        load.write({'line_ids': [(0, 0, {
            'picking_id': self.picking.id,
            'pallet_count': 2,
        })]})
        load.invalidate_recordset()
        self.assertEqual(load.picking_count, 1)
        self.assertGreater(load.total_weight_kg, 0)
        self.assertGreater(load.total_volume_m3, 0)
        self.assertEqual(load.total_pallets, 2)
        self.assertTrue(load.weight_over)
        with self.assertRaises(UserError):
            load.action_plan()

    def test_route_stop_and_cancel(self):
        load = self._create_load()
        stop = self.env['sf.load.stop'].create({
            'load_id': load.id,
            'partner_id': self.customer.id,
            'sequence': 10,
            'notes': 'Dock A',
        })
        self.assertEqual(stop.load_id, load)
        load.action_cancel()
        self.assertEqual(load.state, 'cancelled')

    def test_multi_company_rule(self):
        if 'ir.rule' not in self.env:
            self.skipTest('ir.rule model not available in this Odoo version')
        rules = self.env['ir.rule'].sudo().search([('model_id.model', '=', 'sf.load.plan')])
        if not rules:
            self.skipTest('No record rules configured for sf.load.plan')
        company_b = self.env['res.company'].create({'name': 'Load Company B'})
        user = self.env['res.users'].create({
            'name': 'Load User A',
            'login': 'sf_load_user_a',
            self.group_field: [(4, self.group_user.id)],
        })
        load = self._create_load()
        other = self.env['sf.load.plan'].with_company(company_b).create({
            'carrier_id': self.partner.id,
            'departure_date': fields.Datetime.now(),
            'max_weight_kg': 10,
        })
        visible = self.env['sf.load.plan'].with_user(user).search([('id', '=', other.id)])
        self.assertNotIn(other, visible)
        self.assertIn(load.id, self.env['sf.load.plan'].with_user(user).search([('id', '=', load.id)]).ids)
