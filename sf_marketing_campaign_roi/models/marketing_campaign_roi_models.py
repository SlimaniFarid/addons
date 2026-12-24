# -*- coding: utf-8 -*-
"""Marketing Campaign ROI Tracker models"""
from odoo import api, fields, models


class SfMarketingCampaignRoi(models.Model):
    _name = 'sf.marketing_campaign_roi'
    _description = 'Marketing Campaign ROI Tracker'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc, id desc'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default='New')
    active = fields.Boolean(string='Active', default=True)
    company_id = fields.Many2one('res.company', string='Company', required=True, default=lambda s: s.env.company, tracking=True)
    user_id = fields.Many2one(
        'res.users', string='Responsible', tracking=True,
        index=True, default=lambda self: self.env.user,
        help='Internal owner responsible for this record.')
    campaign_name = fields.Char(string='Campaign', required=True, tracking=True)
    channel = fields.Selection([
        ('email', 'Email'),
        ('social', 'Social Media'),
        ('trade_show', 'Trade Show'),
        ('ppc', 'Paid Search'),
    ], string='Channel', required=True, tracking=True)
    spend = fields.Monetary(string='Spend', required=True, currency_field='currency_id', tracking=True)
    leads_generated = fields.Integer(string='Leads')
    conversions = fields.Integer(string='Conversions')
    revenue_generated = fields.Monetary(string='Revenue', currency_field='currency_id', tracking=True)
    roi_percent = fields.Float(string='ROI %', compute='_compute_roi_percent', store=True, readonly=True)
    currency_id = fields.Many2one(related='company_id.currency_id', store=True, readonly=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('done', 'Done'),
    ], string='Status', default='draft', tracking=True, copy=False)

    @api.depends('spend', 'revenue_generated')
    def _compute_roi_percent(self):
        for rec in self:
            if rec.spend:
                rec.roi_percent = ((rec.revenue_generated - rec.spend) / rec.spend) * 100.0
            else:
                rec.roi_percent = 0.0

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('sf.marketing_campaign_roi') or 'NEW'
        return super().create(vals_list)

    def action_submitted(self):
        self.write({'state': 'submitted'})
        for rec in self:
            vals = {'Record': rec.display_name or rec.name}
            if rec.user_id:
                vals['Responsible'] = rec.user_id.name
            rec.message_post(body=', '.join('%s: %s' % kv for kv in vals.items()))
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
