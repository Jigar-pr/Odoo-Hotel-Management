from odoo import fields, models

class HotelRestaurentFood(models.Model):
    _name = 'hotel.restaurent.food'
    _description = 'Hotel Restaurent Food'
    _rec_name = 'name'

    name = fields.Char(required=True)
    food_price = fields.Float(required=True)
    image = fields.Image() 
    quantity = fields.Integer()

    def action_add_food(self):
        active_id = self.env['hotel.room.line'].browse(self.env.context['active_id'])
        print('============', active_id)
        # print(self._fields)
        self.quantity += 1
        self.env['hotel.restaurent.order'].create({
            'room_number': active_id.room_id.room_number,
            'food_price': self.food_price,
            'food_id': self.id,
            'booking_id': active_id.booking_id,
        })

    def action_confirm_order(self):
        pass