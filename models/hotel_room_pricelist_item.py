from odoo import fields, models, api
from odoo.exceptions import UserError
from datetime import datetime


class HotelRoomPricelistItem(models.Model):
    _name = "hotel.room.pricelist.item"
    _description = "Hotel Room Pricelist Item"

    pricelist_id = fields.Many2one(comodel_name="hotel.room.pricelist")
    hotel_id = fields.Many2one(related="pricelist_id.hotel_id")
    applied_to = fields.Selection(
        [("room", "Room"), ("room_type", "Room Type")],
        default="room_type",
        required=True,
    )
    room_type_id = fields.Many2one(comodel_name="hotel.room.type", required=True)
    discount = fields.Selection(
        [("percentage", "Percentage"), ("fixed_price", "Fixed Price")],
        default="percentage",
    )
    percent_price = fields.Float()
    fixed_price = fields.Float()
    # min_rooms = fields.Integer()
    start_date = fields.Date(default=datetime.now(), required=True)
    end_date = fields.Date(required=True)

    # is_season = fields.Boolean(default=False)
    season_id = fields.Many2one(comodel_name="hotel.season")
    # season_price = fields.Float(related='season_id.price')
    increase_price = fields.Float()
    base_price = fields.Float(related="room_type_id.price")
    total_price = fields.Float(compute="_compute_total_price")

    type = fields.Selection(
        [("season", "Season"), ("discount", "Discount")],
        default="season",
    )

    @api.onchange("season_id")
    def _compute_dates(self):
        if self.type == "season":
            self.start_date = self.season_id.start_date
            self.end_date = self.season_id.end_date
        else:
            self.season_id = False
            self.start_date = False
            self.end_date = False

    # @api.depends('percent_price', 'fixed_price', 'season_price')
    # def _compute_price(self):
    #     if self.season_price == True:
    #         self.price = self.season_price

    @api.depends(
        "increase_price",
        "base_price",
        "fixed_price",
        "percent_price",
        "type",
        "discount",
    )
    def _compute_total_price(self):
        for rec in self:
            if rec.type == "season":
                rec.total_price = rec.base_price + rec.increase_price
            else:
                if rec.discount == "fixed_price":
                    rec.total_price = rec.base_price - rec.fixed_price
                else:
                    rec.total_price = rec.base_price * (1 - (rec.percent_price / 100))

    @api.onchange("room_type_id", "start_date", "end_date")
    def _check_price_rule(self):
        print("==============", self)
        same_type_id = self.search(
            [
                ("room_type_id", "in", self.room_type_id.ids),
                ("hotel_id", "=", self.hotel_id.id),
                ("start_date", "<=", self.start_date),
                ("end_date", ">=", self.end_date),
            ]
        )
        if same_type_id:
            if (same_type_id.start_date <= self.start_date <= same_type_id.end_date) and (same_type_id.start_date <= self.end_date <= same_type_id.end_date):
                raise UserError("This price rule is already exist for this season.")
