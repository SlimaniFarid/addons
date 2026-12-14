# -*- coding: utf-8 -*-
from odoo import models


class SfGiftActivityMixin(models.AbstractModel):
    _name = 'sf.gift.activity.mixin'
    _description = 'Gift Activity Mixin'

    def _sf_check_todo(self, todo_type, subject, note=None):
        self.ensure_one()
        # accept xmlid string, int id, or record
        if isinstance(todo_type, str):
            todo_rec = self.env.ref(todo_type, raise_if_not_found=False)
            activity_type_id = todo_rec.id if todo_rec else False
            xmlid = todo_type
        elif isinstance(todo_type, int):
            activity_type_id = todo_type
            xmlid = None
        else:
            activity_type_id = todo_type.id
            xmlid = None
        existing = self.activity_ids.filtered(
            lambda a: a.activity_type_id.id == activity_type_id
            and a.summary == subject
        )
        # exclude done activities if field exists
        existing = existing.filtered(lambda a: not getattr(a, 'done', False))
        if existing:
            return existing[0]
        if xmlid:
            return self.activity_schedule(xmlid, summary=subject, note=note)
        return self.activity_schedule(activity_type_id=activity_type_id, summary=subject, note=note)