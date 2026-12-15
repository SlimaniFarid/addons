# -*- coding: utf-8 -*-
from odoo import api, fields, models


class SfHotelRoom(models.Model):
    _name = 'sf.hotel.room'
    _description = 'Hotel Room'
    _order = 'number'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Number', required=True, index=True)
    number = fields.Integer(string='Room number', index=True)
    floor = fields.Char(string='Floor')
    room_type = fields.Selection([
        ('single', 'Single'),
        ('double', 'Double'),
        ('twin', 'Twin'),
        ('suite', 'Suite'),
        ('other', 'Other'),
    ], string='Room type', required=True, default='single')
    capacity = fields.Integer(string='Capacity', default=1)
    base_price = fields.Float(string='Base price per night')
    status = fields.Selection([
        ('available', 'Available'),
        ('occupied', 'Occupied'),
        ('maintenance', 'Maintenance'),
        ('reserved', 'Reserved'),
    ], string='Status', default='available', required=True, tracking=True,
       index=True)
    housekeeping_ids = fields.One2many('sf.hotel.housekeeping', 'room_id',
                                       string='Housekeeping tasks')
    active = fields.Boolean(string='Active', default=True)
    company_id = fields.Many2one('res.company', string='Company',
                                 default=lambda self: self.env.company,
                                 required=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name'):
                vals['name'] = self.env['ir.sequence'].next_by_code('sf.hotel.room') or 'NEW'
        return super().create(vals_list)

# --- business booster (auto) ---
class _Boost(models.Model):
    _inherit = 'sf.hotel.extra'

    user_id = fields.Many2one(
        'res.users', string='Responsible', tracking=True,
        index=True, default=lambda self: self.env.user,
        help='Internal owner responsible for this record.')
    def action_done(self):
        res = super().action_done()
        for rec in self:
                vals = {'Record': rec.display_name or rec.name}
                vals['Responsible'] = rec.user_id.name
                rec.message_post(body=', '.join('%s: %s' % kv for kv in vals.items()))
        return res

