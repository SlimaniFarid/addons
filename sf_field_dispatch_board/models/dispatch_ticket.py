# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class DispatchTicket(models.Model):
    _name = 'sf.field.dispatch.board.dispatch.ticket'
    _description = 'Dispatch Ticket'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    currency_id = fields.Many2one(related='company_id.currency_id', store=True)
    company_id = fields.Many2one('res.company', string='Company', required=True, store=True, default=lambda self: self.env.company)

    name = fields.Char(string='Name', required=True, default='New', copy=False)
    partner_id = fields.Many2one('res.partner', string='Partner', required=True)
    technician_id = fields.Many2one('res.users', string='Technician')
    priority = fields.Selection([('low', 'Low'), ('normal', 'Normal'), ('high', 'High'), ('urgent', 'Urgent')], string='Priority', default='normal')
    scheduled_date = fields.Date(string='Scheduled Date')
    state = fields.Selection([('new', 'New'), ('assigned', 'Assigned'), ('en_route', 'En Route'), ('in_progress', 'In Progress'), ('done', 'Done'), ('cancelled', 'Cancelled')], string='State', default='new', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name'):
                vals['name'] = self.env['ir.sequence'].next_by_code('sf.field.dispatch.board.dispatch.ticket') or _('New')
        return super().create(vals_list)

    def _get_next_state(self):
        states = [s[0] for s in self._fields['state'].selection]
        idx = states.index(self.state)
        return states[min(idx + 1, len(states) - 1)]

    def action_confirm(self):
        for rec in self:
            if rec.state in ('done', 'cancelled'):
                raise UserError(_('Done or cancelled records cannot be confirmed.'))
            rec.state = rec._get_next_state()
        return True

    def action_cancel(self):
        self.write({'state': 'cancelled'})


# --- business booster (auto) ---
class _Boost(models.Model):
    _inherit = 'sf.field.dispatch.board.dispatch.ticket'

    active = fields.Boolean(string='Active', default=True)
    user_id = fields.Many2one(
        'res.users', string='Responsible', tracking=True,
        index=True, default=lambda self: self.env.user,
        help='Internal owner responsible for this record.')


# --- wave_final ---
class _RefreshBusiness(models.Model):
    _inherit = 'sf.field.dispatch.board.dispatch.ticket'

    def action_refresh_business(self):
        """Post a status summary to chatter (generic)."""
        for rec in self:
            parts = []
            for fname in ('state', 'user_id', 'company_id'):
                val = getattr(rec, fname, False)
                if val:
                    parts.append('{0}: {1}'.format(
                        fname, val.display_name if hasattr(val, 'display_name')
                        else val))
            rec.message_post(body=' | '.join(parts) or 'No data.')
        return True
