# -*- coding: utf-8 -*-
from odoo import _, models, api, fields


class SfEventsActivityMixin(models.AbstractModel):
    _name = 'sf.events.activity.mixin'
    _description = 'Events Activity Mixin'

    def _sf_check_todo(self, todo_type, subject, note=None):
        self.ensure_one()
        if not hasattr(todo_type, '_name'):
            if isinstance(todo_type, str):
                todo_type = self.env.ref(todo_type)
            else:
                todo_type = self.env['mail.activity.type'].browse(todo_type)
        existing = self.activity_ids.filtered(
            lambda a: a.activity_type_id == todo_type
            and a.summary == subject
            and not a.date_done
        )
        if existing:
            return existing[0]
        _ext = self.env['ir.model.data'].sudo().search([
            ('model', '=', 'mail.activity.type'), ('res_id', '=', todo_type.id)], limit=1)
        _xmlid = _ext.complete_name if _ext else 'mail.mail_activity_data_todo'
        return self.activity_schedule(
            _xmlid,
            summary=subject,
            note=note,
        )
