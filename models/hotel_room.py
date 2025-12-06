from odoo import fields, models, api


class HotelRoom(models.Model):
    _name = "hotel.room"
    _description = "Hotel Rooms"
    _rec_name = "room_number"

    hotel_id = fields.Many2one("hotel.hotel", string="Hotel Name")
    room_number = fields.Char(copy=False)
    floor = fields.Integer(required=True)
    room_image = fields.Image(string="Room Image")
    room_status = fields.Selection(
        [("available", "Available"), ("under_maintenance", "Under Maintenance")]
    )
    price = fields.Float(related="room_type_id.price")

    booking_id = fields.Many2one(comodel_name="hotel.booking")
    room_type_id = fields.Many2one(comodel_name="hotel.room.type")
    policy_ids = fields.One2many(comodel_name='hotel.policy', inverse_name='hotel_id', related='hotel_id.policy_ids')
    max_adults = fields.Integer(related="room_type_id.max_adult")
    max_childs = fields.Integer(related="room_type_id.max_child")
    capacity = fields.Integer(related='room_type_id.capacity', readonly=False, store=True)
    service_ids = fields.One2many(
        comodel_name="hotel.room.service", inverse_name="room_id"
    )

    room_specification_ids = fields.Many2many(comodel_name="hotel.room.specification")
    is_room_added = fields.Boolean(default=False)
    hotel_room_pricelist_id = fields.Many2one(comodel_name='hotel.room.pricelist')

    # @api.onchange()

    def action_add_room(self):
        booking_active_id = self.env["hotel.booking"].browse(
            self.env.context["active_id"]
        )
        booking_active_id.hotel_room_line_ids = [
            (
                0,
                0,
                {
                    "room_id": self.id,
                    "booking_id": booking_active_id,
                },
            )
        ]

        booking_active_id.total_amount = sum(booking_active_id.hotel_room_line_ids.mapped('price_per_night'))
        return {
            "type": "ir.actions.act_window",
            "res_model": "hotel.booking",
            "view_mode": "form",
            "res_id": booking_active_id.id,
        }

    def action_book_now(self):
        room_ids = self.search([("id", "in", self.hotel_id.room_ids.ids)])
        print("================", room_ids)
        for room_id in room_ids:
            room_id.is_room_added = True

        active_id = self.env['hotel.show.room'].browse(self.env.context['active_id'])
        price_per_night = self.price * (active_id.check_out_date - active_id.check_in_date).days
        print('+++++++++++===', price_per_night)

        book = self.env["hotel.booking"].create(
            {
                "hotel_id": self.hotel_id.id,
                'adults': active_id.adults,
                'childs': active_id.childs,
                'check_in_date': active_id.check_in_date,
                'check_out_date': active_id.check_out_date,
                'total_amount': price_per_night,
                'hotel_room_pricelist_id': self.hotel_room_pricelist_id.id,
                "hotel_room_line_ids": [
                    (
                        0,
                        0,
                        {
                            "room_id": self.id,
                            "booking_id": self.booking_id,
                            'price_per_night': price_per_night,
                        },
                    )
                ],
            }
        )

        return {
            "type": "ir.actions.act_window",
            "res_model": "hotel.booking",
            "view_mode": "form",
            "res_id": book.id,
            # "context": {"max_adults": self.max_adults, "max_childs": self.max_childs},
        }