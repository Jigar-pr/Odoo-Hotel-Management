from odoo import fields, models, api

class HotelRoomMemberDetail(models.Model):
    _name = 'hotel.room.member.detail'
    _description = 'Hotel Room Memeber Details'

    name = fields.Char(required=True)
    age = fields.Integer(required=True)
    is_adult = fields.Boolean(default=False)