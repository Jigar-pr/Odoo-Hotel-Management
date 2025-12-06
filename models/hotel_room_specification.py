from odoo import fields, models, api

class HotelRoomSpecification(models.Model):
    _name = 'hotel.room.specification'
    _description = 'Hotel Room Specification'

    name = fields.Char()
    hotel_id = fields.Many2one(comodel_name='hotel.hotel')