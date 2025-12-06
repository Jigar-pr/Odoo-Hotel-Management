from odoo import fields, models, api

class HotelAmenity(models.Model):
    _name = 'hotel.amenity'
    _description = 'Hotel Amenity'

    name=fields.Char(required=True)

