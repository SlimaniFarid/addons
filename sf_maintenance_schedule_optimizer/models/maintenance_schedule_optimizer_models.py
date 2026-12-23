# -*- coding: utf-8 -*-
"""Maintenance Schedule Optimizer models"""
from odoo import api, fields, models


class SfMaintenanceScheduleOptimizer(models.Model):
    _name = 'sf.maintenance_schedule_optimizer'
    _description = 'Maintenance Schedule Optimizer'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc, id desc'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default='New')
    active = fields.Boolean(string='Active', default=True)
    company_id = fields.Many2one('res.company', string='Company', required=True, default=lambda s: s.env.company, tracking=True)
    equipment_id = fields.Many2one('maintenance.equipment', string='Equipment', required=True, tracking=True)
    user_id = fields.Many2one(
        'res.users', string='Responsible', tracking=True,
        index=True, default=lambda self: self.env.user,
        help='Internal owner responsible for this record.')
    criticality = fields.Selection([
        ('critical', 'Critical'),
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ], string='Criticality', required=True, default='medium', tracking=True)
    optimal_frequency_days = fields.Integer(string='Optimal Frequency (days)', default=30)
    production_impact = fields.Text(string='Production Impact')
    recommended_window = fields.Char(string='Recommended Window')
    currency_id = fields.Many2one(related='company_id.currency_id')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('done', 'Done'),
    ], string='Status', default='draft', tracking=True, copy=False)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('sf.maintenance_schedule_optimizer') or 'NEW'
        return super().create(vals_list)

    def action_submitted(self):
        for rec in self:
            rec.write({'state': 'submitted'})
            rec.message_post(body='Submitted by %s.' % (rec.env.user.display_name or 'User'))

    def action_done(self):
        for rec in self:
            rec.write({'state': 'done'})
            rec.message_post(body='Marked as done by %s.' % (rec.env.user.display_name or 'User'))

    def action_refresh_business(self):
        """Post a status summary to chatter (generic)."""
        for rec in self:
            parts = []
            for fname in ('state', 'user_id', 'company_id', 'equipment_id'):
                val = getattr(rec, fname, False)
                if val:
                    parts.append('{0}: {1}'.format(
                        fname, val.display_name if hasattr(val, 'display_name') else val))
            rec.message_post(body=' | '.join(parts) or 'No data.')
        return True
