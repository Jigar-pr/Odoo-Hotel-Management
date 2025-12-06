from odoo import fields, models, api

class HotelBookingCancel(models.Model):
    _name = 'hotel.booking.cancel'
    _description = 'Hotel Booking Cancelation'

    reason = fields.Text(required=True)
    
    def action_booking_cancel(self):
        booking_active_id = self.env['hotel.booking'].browse(self.env.context['active_id'])
        booking_active_id.cancellation_reason = self.reason
        booking_active_id.booking_status = 'cancelled'