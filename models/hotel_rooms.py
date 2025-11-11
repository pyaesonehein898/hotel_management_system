from odoo import fields, models,api,_


class HotelRooms(models.Model):
    _name = 'hotel.room'
    _description = 'Hotel Room'

    name = fields.Char(string='Room Number', required=True)
    floor_id = fields.Many2one('hotel.floor', string='Floor', required=True)
    state = fields.Selection([
        ('available', 'Available'),
        ('unavailable', 'Occupied'),
    ])
    phone_number = fields.Char(string='Room Phone Number', required=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("name"):
                vals["name"] = _("New")
        return super().create(vals_list)
