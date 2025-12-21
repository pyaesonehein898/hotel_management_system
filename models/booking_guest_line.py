from odoo import fields, models


class GuestList(models.Model):
     _name = 'booking.guest.line'
     _description = 'Guest List'
     _inherits = {'hotel.guest':'guest_id'}

     guest_id = fields.Many2one('hotel.guest', string='Guest Name',        
        tracking=True,
        ondelete="restrict"
     )
     booking_id = fields.Many2one('room.booking', string='Booking Reference')
