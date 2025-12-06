from odoo import fields, models, api

class HotelAddRoom(models.TransientModel):
    _name = 'hotel.add.room'
    _description = 'Hotel Room Add'

    available_room_ids = fields.Many2many(comodel_name='hotel.room')

    def add_rooms(self):
        pass
        