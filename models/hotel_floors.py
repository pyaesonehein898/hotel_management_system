from odoo import fields, models


class HotelFloors(models.Model):
    _name = 'hotel.floor'
    _description = 'Hotel Floors'

    name = fields.Integer(string='Floor', required=True)
    room_ids = fields.One2many('hotel.room','floor_id',string='Rooms')

