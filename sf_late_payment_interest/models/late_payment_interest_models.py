# -*- coding: utf-8 -*-
"""Late Payment Interest Calculator models"""
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class SfLateInterest(models.Model):
    _name = 'sf.late.interest'
    _description = 'Late Interest Run'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc, id desc'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default='New')
    company_id = fields.Many2one(
        'res.company', string='Company', required=True,
        default=lambda s: s.env.company, tracking=True)
    rate_percent = fields.Float(string='Annual Rate %', default=5.0)
    grace_days = fields.Integer(string='Grace Days', default=30)
    as_of_date = fields.Date(string='As Of', default=fields.Date.today)
    total_interest = fields.Float(string='Total Interest')
    invoice_count = fields.Integer(string='Overdue Invoices')
    notes = fields.Text(string='Notes')
    currency_id = fields.Many2one(related='company_id.currency_id')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('computed', 'Computed'),
        ('invoiced', 'Invoiced'),
    ], string='Status', default='draft', tracking=True, copy=False)
    active = fields.Boolean(string='Active', default=True)
    user_id = fields.Many2one(
        'res.users', string='Responsible', tracking=True,
        index=True, default=lambda self: self.env.user,
        help='Internal owner responsible for this record.')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sf.late.interest') or 'NEW'
        return super().create(vals_list)

    def action_computed(self):
        for rec in self:
            as_of = rec.as_of_date or fields.Date.today()
            domain = [
                ('company_id', '=', rec.company_id.id),
                ('move_type', '=', 'out_invoice'),
                ('state', '=', 'posted'),
                ('payment_state', 'not in', ('paid', 'in_payment', 'reversed')),
                ('amount_residual', '>', 0),
                ('invoice_date_due', '!=', False),
            ]
            moves = self.env['account.move'].search(domain)
            overdue = self.env['account.move']
            total = 0.0
            for move in moves:
                due = move.invoice_date_due
                grace_limit = fields.Date.add(due, days=rec.grace_days or 0)
                if grace_limit < as_of:
                    days_overdue = (as_of - grace_limit).days
                    total += move.amount_residual * (rec.rate_percent or 0.0) / 100.0 * days_overdue / 365.0
                    overdue |= move
            rec.write({
                'state': 'computed',
                'total_interest': total,
                'invoice_count': len(overdue),
            })

    def action_invoiced(self):
        self.write({'state': 'invoiced'})

    def action_reset_draft(self):
        self.write({'state': 'draft'})
