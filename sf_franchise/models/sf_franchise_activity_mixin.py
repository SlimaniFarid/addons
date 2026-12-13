# -*- coding: utf-8 -*-
from odoo import models


class SfFranchiseActivityMixin(models.AbstractModel):
    _name = 'sf.franchise.activity.mixin'
    _description = 'Franchise Activity Mixin'

    def _sf_check_todo(self, todo_type, subject, note=None):
        self.ensure_one()
        existing = self.activity_ids.filtered(
            lambda a: a.activity_type_id == todo_type
            and a.summary == subject
            and a.state != 'done'
        )
        if existing:
            return existing[0]
        act_type_id = todo_type.id if hasattr(todo_type, 'id') else todo_type
        vals = {
            'activity_type_id': act_type_id,
            'summary': subject,
            'note': note,
        }
        # Odoo 18+ activity_schedule signature compatibility
        try:
            return self.activity_schedule(act_type_xmlid='', **vals)
        except TypeError:
            return self.activity_schedule(**vals)