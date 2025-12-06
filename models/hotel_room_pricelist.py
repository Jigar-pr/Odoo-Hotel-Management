from odoo import fields, models, api

class HotelRoomPrice(models.Model):
    _name = 'hotel.room.pricelist'
    _description = 'Hotel Room Price Rule'

    name = fields.Char()
    # room_type_id = fields.Many2one(comodel_name='hotel.room.type')
    hotel_id = fields.Many2one(comodel_name='hotel.hotel')
    item_ids = fields.One2many(comodel_name='hotel.room.pricelist.item', inverse_name='pricelist_id')
    season_id = fields.Many2one(comodel_name='hotel.season')
    price = fields.Float()

    def unlink(self):
        self.item_ids.unlink()
        return super().unlink()

