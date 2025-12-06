from odoo import fields, models, api


class HotelBookingLine(models.Model):
    _name = "hotel.room.line"
    _description = "Hotel Booking Line"

    booking_id = fields.Many2one(comodel_name="hotel.booking")
    room_id = fields.Many2one("hotel.room")
    room_type_id = fields.Many2one(
        comodel_name="hotel.room.type", related="room_id.room_type_id"
    )
    booking_status = fields.Selection(related="booking_id.booking_status")
    max_adults = fields.Integer(related="room_type_id.max_adult")
    max_childs = fields.Integer(related="room_type_id.max_child")
    discount_amount = fields.Char()
    increased_price = fields.Float()
    base_price = fields.Float(related="room_type_id.price")
    days_booked_for = fields.Integer(related="booking_id.days_booked_for")
    price_per_night = fields.Float(compute="_compute_price_per_night", store=True)

    @api.depends("base_price", "days_booked_for")
    def _compute_price_per_night(self):
        for rec in self:
            rec.price_per_night = rec.base_price * rec.days_booked_for

    def acction_add_meal(self):
        restaurent_id = self.env["hotel.restaurent"].search(
            [("hotel_id", "=", self.booking_id.hotel_id.id)]
        )
        print(restaurent_id)
        food_ids = self.env["hotel.restaurent.food"].search(
            [("id", "in", restaurent_id.food_ids.ids)]
        )

        return {
            "type": "ir.actions.act_window",
            "name": "Food",
            "res_model": "hotel.restaurent.food",
            "view_mode": "kanban",
            "target": "new",
            # "res_id": restaurent_id.id,
            "views": [
                (
                    self.env.ref("hotel.hotel_restaurent_food_view_kanban_123").id,
                    "kanban",
                )
            ],
            "domain": [("id", "in", food_ids.ids)],
        }
