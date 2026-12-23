# -*- coding: utf-8 -*-
"""Maintenance Cost Tracker models"""
from odoo import api, fields, models


class SfMaintenanceCostTracker(models.Model):
    _name = 'sf.maintenance_cost_tracker'
    _description = 'Maintenance Cost Tracker'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc, id desc'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default='New')
    company_id = fields.Many2one(
        'res.company', string='Company', required=True,
        default=lambda s: s.env.company, tracking=True)
    equipment_id = fields.Many2one('maintenance.equipment', string='Equipment', required=True, tracking=True)
    period = fields.Char(string='Period', required=True, tracking=True)
    preventive_cost = fields.Monetary(string='Preventive Cost')
    corrective_cost = fields.Monetary(string='Corrective Cost')
    parts_cost = fields.Monetary(string='Parts Cost')
    total_cost = fields.Monetary(string='Total Cost', compute='_compute_total_cost', store=True)
    currency_id = fields.Many2one(related='company_id.currency_id')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('done', 'Done'),
    ], string='Status', default='draft', tracking=True, copy=False)
    active = fields.Boolean(string='Active', default=True)
    user_id = fields.Many2one(
        'res.users', string='Responsible', tracking=True,
        index=True, default=lambda self: self.env.user,
        help='Internal owner responsible for this record.')

    @api.depends('preventive_cost', 'corrective_cost', 'parts_cost')
    def _compute_total_cost(self):
        for rec in self:
            rec.total_cost = (rec.preventive_cost or 0.0) + (rec.corrective_cost or 0.0) + (rec.parts_cost or 0.0)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sf.maintenance_cost_tracker') or 'NEW'
        return super().create(vals_list)

    def action_submitted(self):
        for rec in self:
            rec.write({'state': 'submitted'})
            rec.message_post(body='Submitted | Responsible: %s' % (rec.user_id.display_name or '-'))
        return True

    def action_done(self):
        self.write({'state': 'done'})
        return True

    def action_refresh_business(self):
        """Post a status summary to chatter (generic)."""
        for rec in self:
            parts = []
            for fname in ('state', 'user_id', 'company_id'):
                val = getattr(rec, fname, False)
                if val:
                    parts.append('{0}: {1}'.format(
                        fname, val.display_name if hasattr(val, 'display_name') else val))
            rec.message_post(body=' | '.join(parts) or 'No data.')
        return True
