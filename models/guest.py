from odoo import fields, models


class Guest(models.Model):
    _name = 'hotel.guest'
    _description = 'Hotel Guest'

    name = fields.Char('Guest Name')
    nrc_field = fields.Char('NRC',required=True)