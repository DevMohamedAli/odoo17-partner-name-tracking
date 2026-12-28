from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    # Standard mail tracking: every rename made through the ORM (form, import, other modules)
    # logs "Name: old -> new" in the contact's chatter.
    name = fields.Char(tracking=True)
