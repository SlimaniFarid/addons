# -*- coding: utf-8 -*-
from odoo import models


class SfLaundryActivityMixin(models.AbstractModel):
    _name = 'sf.laundry.activity.mixin'
    _description = 'Laundry Activity Mixin'

    def _sf_check_todo(self, todo_type, subject, note=None):
        self.ensure_one()
        if not todo_type:
            return False
        existing = self.activity_ids.filtered(
            lambda a: a.activity_type_id.id == todo_type.id
            and a.summary == subject
        )
        if existing:
            return existing[:1]
        return self.activity_schedule(
            'mail.mail_activity_data_todo',
            summary=subject,
            note=note,
        )