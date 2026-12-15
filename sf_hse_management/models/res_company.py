# -*- coding: utf-8 -*-
from odoo import _, fields, models, api


class HseResCompany(models.Model):
    _inherit = 'res.company'

    sf_hse_last_major_incident = fields.Datetime(
        string='Last Major/Critical Incident')

# --- business booster (auto) ---
class _Boost(models.Model):
    _inherit = 'sf.hse.incident'

    is_overdue = fields.Boolean(
        string='Overdue', compute='_boost_is_overdue',
        store=True)

    @api.depends('state')
    def _boost_is_overdue(self):
        today = fields.Date.context_today(self)
        for rec in self:
            _date_candidates = ['due_date','end_date','date_deadline','expiration_date','expiry_date','deadline','last_review_date','response_due_date','review_date','download_expiry_date','date']
            dl = None
            for _fn in _date_candidates:
                if _fn in rec._fields:
                    dl = rec[_fn]
                    break
            terminal = False

            terminal = rec.state in ('done', 'cancelled', 'closed', 'resolved', 'expired', 'rejected', 'obsolete', 'archived')

            val = dl
            if val is not None and hasattr(val, 'hour'):
                val = val.date()
            elif val is not None and not hasattr(val, 'year'):
                try:
                    import datetime as _dt
                    val = _dt.date.fromisoformat(str(val)[:10])
                except ValueError:
                    val = None
            rec.is_overdue = bool(val) and not terminal and val < today

    def action_done(self):
        res = super().action_done()
        for rec in self:
                vals = {'Record': rec.display_name or rec.name}
                vals['Deadline'] = str(rec.due_date)
                rec.message_post(body=', '.join('%s: %s' % kv for kv in vals.items()))
        return res


# --- wave_final ---
class _RefreshBusiness(models.Model):
    _inherit = 'sf.hse.incident'

    def action_refresh_business(self):
        """Pull employee tenure and status."""
        for rec in self:
            emp = getattr(rec, 'employee_id', False)
            if not emp:
                continue
            hire = emp.first_contract_date or False
            years = ''
            if hire:
                delta = (fields.Date.context_today(rec) - hire).days
                years = ', tenure {:.1f}y'.format(delta / 365.25)
            rec.message_post(body=_('{name} ({dept}){tenure}, '
                                    'active={act}.').format(
                name=emp.name,
                dept=emp.department_id.name or '-',
                tenure=years,
                act=emp.active))
        return True
