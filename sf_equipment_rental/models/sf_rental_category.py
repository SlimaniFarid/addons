# -*- coding: utf-8 -*-
from odoo import api, fields, models


class SfRentalCategory(models.Model):
    _name = 'sf.rental.category'
    _description = 'Rental Equipment Category'
    _order = 'name asc'

    name = fields.Char(string='Name', required=True, copy=False)
    description = fields.Text(string='Description')
    company_id = fields.Many2one('res.company', string='Company', store=True, default=lambda self: self.env.company)

    @api.model_create_multi

    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name'):
                vals['name'] = self.env['ir.sequence'].next_by_code('sf.rental.category')
                if not vals['name']:
                    _seq = self.env['ir.sequence'].sudo().search([('code', '=', 'sf.rental.category')], limit=1)
                    vals['name'] = _seq.next_by_id() if _seq else vals.get('name')
        return super().create(vals_list)