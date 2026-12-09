# -*- coding: utf-8 -*-
from odoo import api, fields, models


class SfRentalDamage(models.Model):
    _name = 'sf.rental.damage'
    _description = 'Rental Damage'
    _order = 'id desc'

    name = fields.Char(string='Name', required=True, copy=False)
    inspection_id = fields.Many2one('sf.rental.inspection', string='Inspection', required=True, ondelete='cascade')
    description = fields.Char(string='Description', required=True)
    penalty_amount = fields.Monetary(string='Penalty', currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency', related='company_id.currency_id', readonly=True, store=True)
    company_id = fields.Many2one('res.company', string='Company', store=True, default=lambda self: self.env.company)

    @api.model_create_multi

    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name'):
                vals['name'] = self.env['ir.sequence'].next_by_code('sf.rental.damage')
                if not vals['name']:
                    _seq = self.env['ir.sequence'].sudo().search([('code', '=', 'sf.rental.damage')], limit=1)
                    vals['name'] = _seq.next_by_id() if _seq else vals.get('name')
            if vals.get('inspection_id') and not vals.get('company_id'):
                inspection = self.env['sf.rental.inspection'].browse(vals['inspection_id'])
                vals['company_id'] = inspection.company_id.id
        return super().create(vals_list)