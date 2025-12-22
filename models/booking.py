from odoo import fields, models,api,_


class Booking(models.Model):
    _name = 'room.booking'
    _description = 'Booking'
    _rec_name = 'ref'

    ref = fields.Char(string='Reference',readonly=True)
    room_id = fields.Many2one('hotel.room', string='Room')
    floor = fields.Many2one(related='room_id.floor_id', string='Floor')
    room_phone_number = fields.Char(string='Room Phone Number',related='room_id.phone_number')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('check_in', 'Check In'),
        ('check_out', 'Check Out'),
        ('cancelled', 'Cancelled')
    ])
    check_in = fields.Datetime(string='Check In')
    check_out = fields.Datetime(string='Check Out')
    total_sessions = fields.Integer('Total Sessions')
    guest_line_ids = fields.One2many('booking.guest.line','booking_id')


    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("ref", _("New")) == _("New"):
                vals["ref"] = self.env["ir.sequence"].next_by_code("room.booking") or _("New")
        return super().create(vals_list)
    

    def check_in_booking(self):
        for record in self:
            record.state = 'check_in'
            record.room_id.is_available = False
            record.room_id.state = 'unavailable'
            record.check_in = fields.Datetime.now()

    def check_out_booking(self):
        for record in self:
            record.state = 'check_out'
            record.room_id.is_available = True
            record.room_id.state = 'available'
            record.check_out = fields.Datetime.now()

    def confirm_booking(self):
        for record in self:
            record.state = 'confirmed'
            record.room_id.is_available = False
            record.room_id.state = 'booked'

    def cancel_booking(self):
        for record in self:
            record.state = 'cancelled'
            record.room_id.is_available = True
            record.room_id.state = 'available'
    
