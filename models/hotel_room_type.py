from odoo import fields, models, api

class HotelRoomType(models.Model):
    _name = 'hotel.room.type'
    _description = 'Hotel Room Type'

    name = fields.Char(required=True)
    max_adult = fields.Integer(required=True)
    max_child = fields.Integer()
    capacity = fields.Integer(compute='_compute_capacity')
    price = fields.Float()

    room_ids = fields.One2many(comodel_name='hotel.room', inverse_name='room_type_id')
    # service_ids = fields.Many2many(string='Services')
    # amenity_ids = fields.Many2many(string='Amenities')

    def _compute_capacity(self):
        for rec in self:
            rec.capacity = rec.max_adult + rec.max_child
            print(rec.capacity)