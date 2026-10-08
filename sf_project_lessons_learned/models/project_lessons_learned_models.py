# -*- coding: utf-8 -*-
"""Project Lessons Learned models"""
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class SfProjectLessonsLearned(models.Model):
    _name = 'sf.project_lessons_learned'
    _description = 'Project Lessons Learned'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc, id desc'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default='New')
    company_id = fields.Many2one('res.company', string='Company', required=True, default=lambda s: s.env.company, tracking=True)
    project_id = fields.Many2one(
        'project.project', string='Project', required=True, tracking=True, index=True,
        domain="[('company_id', '=', company_id)]",
        help='Project this lessons-learned record belongs to.')
    phase = fields.Char(string='Phase')
    went_well = fields.Html(string='What Went Well')
    to_improve = fields.Html(string='What to Improve')
    recommendations = fields.Html(string='Recommendations')
    currency_id = fields.Many2one(related='company_id.currency_id')
    date_deadline = fields.Date(
        string='Deadline', tracking=True,
        help='Target date to close this review. Past deadline on a non-done record flags it as overdue.')
    is_overdue = fields.Boolean(
        string='Overdue', compute='_compute_is_overdue', store=True, index=True,
        help='Deadline passed while the record is not done.')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('done', 'Done'),
        ], string='Status', default='draft', tracking=True, copy=False)

    @api.depends('date_deadline', 'state')
    def _compute_is_overdue(self):
        today = fields.Date.context_today(self)
        for rec in self:
            rec.is_overdue = bool(rec.date_deadline and rec.date_deadline < today and rec.state != 'done')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sf.project_lessons_learned') or 'NEW'
        return super().create(vals_list)

    def action_submitted(self):
        self.write({'state': 'submitted'})

    def action_done(self):
        self.write({'state': 'done'})

# --- business booster (auto) ---
class _Boost(models.Model):
    _inherit = 'sf.project_lessons_learned'

    active = fields.Boolean(string='Active', default=True)
    user_id = fields.Many2one(
        'res.users', string='Responsible', tracking=True,
        index=True, default=lambda self: self.env.user,
        help='Internal owner responsible for this record.')
    def action_submitted(self):
        res = super().action_submitted()
        for rec in self:
                vals = {'Record': rec.display_name or rec.name}
                vals['Responsible'] = rec.user_id.name
                rec.message_post(body=', '.join('%s: %s' % kv for kv in vals.items()))
        return res


# --- wave_final ---
class _RefreshBusiness(models.Model):
    _inherit = 'sf.project_lessons_learned'

    def action_refresh_business(self):
        """Post a status summary to chatter (generic)."""
        for rec in self:
            parts = []
            for fname in ('state', 'project_id', 'user_id', 'company_id'):
                val = getattr(rec, fname, False)
                if val:
                    parts.append('{0}: {1}'.format(
                        fname, val.display_name if hasattr(val, 'display_name')
                        else val))
            rec.message_post(body=' | '.join(parts) or 'No data.')
        return True
