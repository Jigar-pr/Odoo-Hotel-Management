from odoo import fields, models, api

class HotelPolicy(models.Model):
    _name = 'hotel.policy'
    _description = 'Hotel Policy'

    name = fields.Char(required=True)
    description = fields.Char()
    hotel_id = fields.Many2one('hotel.hotel')
    