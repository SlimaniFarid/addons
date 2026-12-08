# -*- coding: utf-8 -*-
from odoo import models


class SfDigitalActivityMixin(models.AbstractModel):
    _name = 'sf.digital.activity.mixin'
    _description = 'Digital Delivery Activity Mixin'

    def _sf_check_todo(self, todo_type, subject, note=None):
        self.ensure_one()
        if isinstance(todo_type, str):
            xmlid = todo_type
            todo_record = self.env.ref(xmlid, raise_if_not_found=False)
        else:
            todo_record = todo_type
            xmlid = todo_type.get_external_id().get(todo_type.id) if todo_type else None
        existing = self.activity_ids.filtered(
            lambda a: a.activity_type_id == todo_record
            and a.summary == subject
            and not a.done
        )
        if existing:
            return existing[0]
        return self.activity_schedule(
            xmlid,
            summary=subject,
            note=note,
        )
