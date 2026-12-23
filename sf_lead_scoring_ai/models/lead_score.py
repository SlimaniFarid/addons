# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class LeadScore(models.Model):
    _name = 'sf.lead.scoring.ai.lead.score'
    _description = 'Lead Score'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'scored_date desc, id desc'

    name = fields.Char(string='Reference', required=True, copy=False, default='New')
    lead_id = fields.Many2one(
        'crm.lead', string='Lead', required=True, ondelete='cascade', tracking=True)
    total_score = fields.Float(string='Total Score', tracking=True)
    grade = fields.Selection(
        [('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D')],
        string='Grade', default='D', tracking=True)
    scored_date = fields.Date(string='Scored Date', default=fields.Date.context_today)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('scored', 'Scored'),
        ('qualified', 'Qualified'),
        ('disqualified', 'Disqualified'),
    ], string='Status', default='draft', tracking=True, copy=False)
    user_id = fields.Many2one(
        'res.users', string='Responsible', tracking=True, index=True,
        default=lambda self: self.env.user)
    company_id = fields.Many2one(
        'res.company', string='Company', required=True, store=True,
        default=lambda self: self.env.company)
    currency_id = fields.Many2one(related='company_id.currency_id', store=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name') or vals.get('name') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sf.lead.scoring.ai.lead.score') or _('New')
        return super().create(vals_list)

    def action_score(self):
        for rec in self:
            if rec.state not in ('draft', 'scored'):
                raise UserError(_('Only draft or scored records can be scored.'))
            rec.state = 'scored'
            rec.scored_date = fields.Date.context_today(self)

    def action_qualify(self):
        for rec in self:
            if rec.state != 'scored':
                raise UserError(_('Only scored records can be qualified.'))
            rec.state = 'qualified'

    def action_disqualify(self):
        for rec in self:
            if rec.state in ('qualified', 'disqualified'):
                raise UserError(_('This record is already finalized.'))
            rec.state = 'disqualified'

    def action_reset_draft(self):
        for rec in self:
            rec.state = 'draft'

    def action_refresh_business(self):
        """Post a status summary to chatter."""
        for rec in self:
            parts = []
            for fname in ('state', 'user_id', 'company_id', 'lead_id', 'grade'):
                val = getattr(rec, fname, False)
                if val:
                    label = val.display_name if hasattr(val, 'display_name') else val
                    parts.append('%s: %s' % (fname, label))
            rec.message_post(body=' | '.join(parts) or _('No data.'))
        return True
