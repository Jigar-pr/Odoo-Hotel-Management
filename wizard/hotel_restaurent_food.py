from odoo import fields, models

class HotelRestaurentFoodTransient(models.TransientModel):
    _name = 'hotel.restaurent.food.transient'
    _description = 'Hotel Restaurent Food'

    restaurent_id = fields.Many2one(comodel_name='hotel.restaurent', default=lambda self:self.get_restaurent_id())
    food_ids = fields.Many2many(related='restaurent_id.food_ids', readonly=False)
    image = fields.Image(related='food_ids.image')
    

    def update_order(self):
        pass

    def get_restaurent_id(self):
        print(self.food_ids)
        return self.env['hotel.room.line'].browse(self.env.context['active_id']).booking_id.hotel_id.restaurent_id.id