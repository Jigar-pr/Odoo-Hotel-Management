from odoo import fields, models, api


class Hotel(models.Model):
    _name = "hotel.hotel"
    _description = "Hotels"
    _rec_name = "name"

    name = fields.Char(required=True)
    location = fields.Char(required=True)
    street = fields.Char()
    landmark = fields.Char()
    city = fields.Char()
    state_id = fields.Many2one(comodel_name='res.country.state')
    zip = fields.Char()
    country_id = fields.Many2one(comodel_name='res.country')
    hotel_image = fields.Image()
    amenity_ids = fields.Many2many(comodel_name="hotel.amenity")
    # food_service_ids = fields.Many2many(comodel_name="hotel.service")
    room_ids = fields.One2many(comodel_name="hotel.room", inverse_name="hotel_id")
    policy_ids = fields.One2many(comodel_name="hotel.policy", inverse_name='hotel_id')
    rating = fields.Selection(
        [
            ("0", "Not Rated"),
            ("1", "Very Poor"),
            ("2", "Poor"),
            ("3", "Average"),
            ("4", "Good"),
            ("5", "Excellent"),
        ]
    )
    restaurent_id = fields.Many2one(comodel_name='hotel.restaurent')

    def action_show_room(self):
        return {
            "type": "ir.actions.act_window",
            "res_model": "hotel.show.room",
            "view_mode": "form",
            "target": "new",
        }