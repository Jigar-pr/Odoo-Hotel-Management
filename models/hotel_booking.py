from odoo import fields, models, api
from datetime import datetime
from odoo.exceptions import UserError


class HotelBooking(models.Model):
    _name = "hotel.booking"
    _description = "Hotel Booking"
    _rec_name = "booking_id"

    booking_id = fields.Char(default="New")
    guest_id = fields.Many2one(comodel_name="hotel.guest")
    aadhar_id = fields.Char(related="guest_id.aadhar_id")
    image = fields.Image(related="guest_id.image")
    member_ids = fields.Many2many(comodel_name="hotel.guest")
    member_ids_length = fields.Integer(compute="_compute_member_ids_length")
    hotel_id = fields.Many2one(comodel_name="hotel.hotel")
    room_ids = fields.One2many(comodel_name="hotel.room", inverse_name="booking_id")
    adults = fields.Integer()
    childs = fields.Integer()
    capacity = fields.Integer()
    booking_status = fields.Selection(
        [
            ("draft", "Draft"),
            ("confirmed", "Confirmed"),
            ("room_alloted", "Room Alloted"),
            ("cancelled", "Cancelled"),
            ("check_out", "Check-Out"),
        ],
        default="draft",
    )
    total_amount = fields.Float()
    check_in_date = fields.Date(default=datetime.today(), readonly=True)
    check_out_date = fields.Date(readonly=True)
    days_booked_for = fields.Integer(compute="_compute_days_booked_for", store=True)
    hotel_room_pricelist_id = fields.Many2one(
        comodel_name="hotel.room.pricelist", domain="[('hotel_id', '=', hotel_id)]"
    )
    hotel_room_line_ids = fields.One2many(
        comodel_name="hotel.room.line",
        inverse_name="booking_id",
        compute="_compute_hotel_room_line",
        store=True,
    )
    booking_date = fields.Datetime(default=datetime.now())
    cancellation_reason = fields.Text()
    account_id = fields.Many2one(comodel_name="account.move")
    payment_status = fields.Selection(
        [("paid", "Paid"), ("not_paid", "Not Paid")],
        compute="_compute_payment_status",
        store=True,
    )

    @api.depends("account_id.payment_state")
    def _compute_payment_status(self):
        for rec in self:
            if rec.account_id:
                if rec.account_id.payment_state == "paid":
                    rec.payment_status = "paid"
                    print(rec.payment_status)
                else:
                    rec.payment_status = "not_paid"
            else:
                rec.payment_status = "not_paid"

    # def acction_add_meal(self):
    #     pass

    @api.depends("member_ids")
    def _compute_member_ids_length(self):
        self.member_ids_length = len(self.member_ids)

    def _check_member_ids_length(self):
        if self.member_ids_length > self.adults:
            raise UserError("You can not add memeber ")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals["booking_id"] = self.env["ir.sequence"].next_by_code(
                "hotel.booking.sequence"
            )
        return super().create(vals_list)

    @api.constrains("member_ids")
    def _check_member(self):
        if len(self.member_ids) > self.adults + self.childs:
            raise UserError(
                f"You can add only {self.adults + self.childs} member's details"
            )

    def confirm_booking_action(self):
        if self.hotel_room_line_ids == False:
            raise UserError("Please add rooms first.")
        else:
            self.booking_status = "confirmed"

            partner_id = self.env["res.partner"].search(
                [
                    ("name", "=", self.guest_id.full_name),
                    ("phone", "=", self.guest_id.phone),
                ]
            )
            journal_id = self.env["account.journal"].search(
                [("type", "=", "sale")], limit=1
            )
            invoice_lines = []
            for hotel_room_line in self.hotel_room_line_ids:
                invoice_lines.append(
                    (
                        0,
                        0,
                        {
                            "name": f"Room {hotel_room_line.room_id.room_number}",
                            "price_unit": hotel_room_line.price_per_night,
                        },
                    )
                )
            invoice_id = self.env["account.move"].create(
                {
                    "partner_id": partner_id.id,
                    "journal_id": journal_id.id,
                    "move_type": "out_invoice",
                    "invoice_date": fields.Date.today(),
                    "invoice_line_ids": invoice_lines,
                }
            )
            self.account_id = invoice_id.id
            # self.payment_status = self.account_id.payment_state
            print(self.account_id.payment_state)
            print(self.payment_status)
            print(self.account_id)
            # self._compute_payment_status()

    @api.onchange("guest_id")
    def add_default_member(self):
        self.member_ids = self.guest_id

    def check_in_action(self):
        if len(self.member_ids) < self.adults + self.childs:
            raise UserError(
                f"Still {(self.adults + self.childs) - len(self.member_ids)} mamber details requirded"
            )
        self.booking_status = "room_alloted"

    def check_out_action(self):
        self.booking_status = "check_out"

    def cancel_booking_action(self):
        return {
            "type": "ir.actions.act_window",
            "name": "Booking Cancelation",
            "res_model": "hotel.booking.cancel",
            "view_mode": "form",
            "target": "new",
        }

    def add_room_action(self):
        action = self.env["ir.actions.act_window"]._for_xml_id(
            "hotel.hotel_management_hotel_room_action"
        )
        print(self.hotel_room_line_ids.mapped("room_id").ids)
        action["domain"] = [
            ("room_status", "=", "available"),
            ("hotel_id", "=", self.hotel_id.id),
            ("id", "not in", self.hotel_room_line_ids.mapped("room_id.id")),
        ]
        print(action)
        return action

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals["booking_id"] = self.env["ir.sequence"].next_by_code(
                "hotel.booking.sequence"
            )
        return super().create(vals_list)

    @api.depends("check_in_date", "check_out_date")
    def _compute_days_booked_for(self):
        for record in self:
            print(record)
            if record.check_in_date and record.check_out_date:
                record.days_booked_for = (
                    record.check_out_date - record.check_in_date
                ).days
            else:
                record.days_booked_for = 0
            print("=============", record.days_booked_for)

    @api.depends(
        "hotel_room_pricelist_id",
        "check_in_date",
        "check_out_date",
        "hotel_room_line_ids",
    )
    def _compute_hotel_room_line(self):
        if self.hotel_room_pricelist_id:
            for room_rec in self.hotel_room_line_ids:
                for price_rule_rec in self.hotel_room_pricelist_id.item_ids:
                    if room_rec.room_type_id.id == price_rule_rec.room_type_id.id:
                        if (
                            price_rule_rec.start_date
                            <= self.check_in_date
                            <= price_rule_rec.end_date
                        ) and (
                            price_rule_rec.start_date
                            <= self.check_out_date
                            <= price_rule_rec.end_date
                        ):
                            if price_rule_rec.type == "season":
                                room_rec.base_price = price_rule_rec.base_price
                                room_rec.increased_price = price_rule_rec.increase_price
                                room_rec.price_per_night = (
                                    price_rule_rec.total_price
                                    * room_rec.days_booked_for
                                )
                            else:
                                if price_rule_rec.discount == "fixed_price":
                                    room_rec.base_price = price_rule_rec.base_price
                                    room_rec.discount_amount = (
                                        price_rule_rec.fixed_price
                                    )
                                    room_rec.price_per_night = (
                                        price_rule_rec.total_price
                                        * room_rec.days_booked_for
                                    )
                                else:
                                    room_rec.base_price = price_rule_rec.base_price
                                    room_rec.discount_amount = (
                                        str(price_rule_rec.percent_price)
                                        + " % "
                                        + "On base price"
                                    )
                                    room_rec.price_per_night = (
                                        price_rule_rec.total_price
                                        * room_rec.days_booked_for
                                    )
                        else:
                            room_rec.discount_amount = 0.0
                            room_rec.increased_price = 0.0
                            room_rec.price_per_night = (
                                room_rec.base_price * room_rec.days_booked_for
                            )
                    else:
                        room_rec.discount_amount = 0.0
                        room_rec.increased_price = 0.0
                        room_rec.price_per_night = (
                            room_rec.base_price * room_rec.days_booked_for
                        )
        else:
            for rec in self.hotel_room_line_ids:
                rec.discount_amount = 0.0
                rec.increased_price = 0.0
                rec.price_per_night = rec.base_price * rec.days_booked_for
        self.total_amount = sum(self.hotel_room_line_ids.mapped("price_per_night"))

    def action_show_invoice(self):
        return {
            "type": "ir.actions.act_window",
            "name": "Invoices",
            "res_model": "account.move",
            "view_mode": "form",
            "res_id": self.account_id.id,
        }