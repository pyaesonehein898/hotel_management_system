from odoo import fields, models


class Booking(models.Model):
    _name = 'room.booking'
    _description = 'Booking'

    name = fields.Char()
    room_id = fields.Many2one('hotel.room', string='Room')
    floor = fields.Many2one(related='room_id.floor_id', string='Floor')
    room_phone_number = fields.Char(string='Room Phone Number',related='room_id.phone_number')
    state = fields.Selection([
        ('check_in', 'Check In'),
        ('check_out', 'Check Out'),
    ])
    check_in = fields.Datetime(string='Check In')
    check_out = fields.Datetime(string='Check Out')
    total_sessions = fields.Integer('Total Sessions')