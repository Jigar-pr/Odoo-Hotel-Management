from odoo import fields, models, api

class HotelRoomService(models.Model):
    _name = 'hotel.room.service'
    _description = 'Hotel Room Services'

    name = fields.Char()
    room_id = fields.Many2one(comodel_name='hotel.room')