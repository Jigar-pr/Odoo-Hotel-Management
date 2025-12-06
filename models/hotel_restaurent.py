from odoo import fields, models

class HotelRestaurent(models.Model):
    _name = 'hotel.restaurent'
    _description = 'Hotel Restaurent'
    _rec_name = "name"

    name = fields.Char(required=True)
    hotel_id = fields.Many2one(comodel_name='hotel.hotel')
    room_id = fields.Many2one(comodel_name='hotel.room')
    food_ids = fields.Many2many(comodel_name='hotel.restaurent.food')
    booking_id = fields.Many2one(comodel_name='hotel.booking')
    order_id = fields.Many2one(comodel_name='hotel.restaurent.order')