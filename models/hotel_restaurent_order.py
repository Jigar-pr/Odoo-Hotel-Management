from odoo import fields, models

class HotelRestaurentOrder(models.Model):
    _name = 'hotel.restaurent.order'
    _description = 'Hotel Restaurent Order'
    _rec_name = 'order_id'

    order_id = fields.Char(default="New")
    restaurent_id = fields.Many2one(comodel_name='hotel.restaurent')
    booking_id = fields.Many2one(comodel_name='hotel.booking')
    room_number = fields.Char(required=True)
    food_id = fields.Many2one(comodel_name='hotel.restaurent.food')
    food_price = fields.Float(required=True)

    # def create(self, vals_list):
    #     for vals in vals_list:
    #         vals["order_id"] = self.env['ir.sequence'].next_by_code('hotel.restaurant.order')
    #     return super().create(vals_list)