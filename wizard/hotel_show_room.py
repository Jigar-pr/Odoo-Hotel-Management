from odoo import fields, models, api
from datetime import datetime
from odoo.exceptions import UserError


class HotelShowRoom(models.TransientModel):
    _name = "hotel.show.room"
    _description = "Hotel Show Room"

    check_in_date = fields.Date(default=datetime.today(), required=True)
    check_out_date = fields.Date()
    adults = fields.Integer(default=1, required=True)
    childs = fields.Integer()
    capacity = fields.Integer(compute="_compute_capacity", store=True)

    def action_find_room(self):
        hotel_active_id = self.env["hotel.hotel"].browse(self.env.context["active_id"])
        # room_active_id = self.env["hotel.room"].browse(self.env.context["active_id"])
        booked_rooms = (
            self.env["hotel.booking"]
            .search(
                [
                    ("hotel_id", "=", hotel_active_id.id),
                    ("check_in_date", "<=", self.check_out_date),
                    ("check_out_date", ">=", self.check_in_date),
                ]
            )
            .mapped("hotel_room_line_ids.room_id")
            .ids
        )


        # price_rule_ids = self.env["hotel.room.pricelist.item"].search(
        #     [
        #         ('pricelist_id.hotel_id', '=', hotel_active_id.id),
        #         ("start_date", "<=", self.check_out_date),
        #         ("end_date", ">=", self.check_in_date)
        #     ]
        # )
        # print('===========', price_rule_ids)
        # rooms = self.env['hotel.room'].search([('hotel_id', '=', hotel_active_id.id), ('room_type_id', 'in', price_rule_ids.mapped('room_type_id.id'))])
        # new_price = []
        # for price_rule in price_rule_ids:
        #     new_price.append(price_rule.id)
        # print(new_price)
        room_ids = self.env["hotel.room"].search([("id", "in", hotel_active_id.room_ids.ids), ('capacity', '>=', self.capacity)])
        for room_id in room_ids:
            # booked_rooms = self.room_ids.mapped(lambda rec: rec.)
            room_id.is_room_added = False

        action = self.env["ir.actions.act_window"]._for_xml_id(
            "hotel.hotel_management_hotel_room_action"
        )
        # room_ids = self.env['hotel.room'].search([('capacity', '>=', self.capacity)])
        print(room_ids)
        action["domain"] = [
            ("room_status", "=", "available"),
            ("hotel_id", "=", hotel_active_id.id),
            ("id", "not in", booked_rooms),
            ("id", "in", room_ids.ids)
        ]
        action["context"] = {
            "adults": self.adults,
            "childs": self.childs,
            # "price_list": new_price
        }
        return action

    @api.depends('adults', 'childs')
    def _compute_capacity(self):
        for rec in self:
            rec.capacity = rec.adults + rec.childs


    @api.constrains("check_in_date", "check_out_date")
    def _check_stay_dates(self):
        if self.check_in_date == False or self.check_out_date == False:
            raise UserError("Please fill the dates.")
        if self.check_in_date < fields.Date().today():
            raise UserError("Check In date must be future date.")
        if self.check_out_date < self.check_in_date:
            raise UserError("Check In date must be lesser then chek-out date")
