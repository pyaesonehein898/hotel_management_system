from odoo import fields, models,api,_


class HotelRooms(models.Model):
    _name = 'hotel.room'
    _description = 'Hotel Room'

    name = fields.Char(string='Room Number', required=True)
    floor_id = fields.Many2one('hotel.floor', string='Floor', required=True)
    state = fields.Selection([
        ('booked', 'Booked'),
        ('available', 'Available'),
        ('unavailable', 'Occupied'),
    ])
    phone_number = fields.Char(string='Room Phone Number', required=True)
    is_available = fields.Boolean(string='Is Available', default=True)

