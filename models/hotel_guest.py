from odoo import fields, models, api
from odoo.exceptions import UserError, ValidationError


class HotelGuest(models.Model):
    _name = "hotel.guest"
    _description = "Custom Hotel Guest"
    _rec_name = "full_name"
    _sql_constraints = [
        ("check_aadhar_id", "unique(aadhar_id)", "This aadhar already exist"),
        ("check_phone", "unique(phone)", "This phone number is already exist.")
    ]

    guest_id = fields.Char(default="New", readonly=True)
    first_name = fields.Char(required=True)
    middle_name = fields.Char()
    last_name = fields.Char(required=True)
    full_name = fields.Char(compute="_compute_full_name", store=True)
    phone = fields.Char(required=True, size=10)
    email = fields.Char()
    image = fields.Image()
    street = fields.Char()
    street2 = fields.Char()
    city = fields.Char()
    state_id = fields.Many2one("res.country.state")
    zip = fields.Char()
    country_id = fields.Many2one("res.country")
    aadhar_id = fields.Char(required=True, size=12)
    age = fields.Integer()
    gender = fields.Selection(
        [("male", "Male"), ("female", "Female"), ("other", "Other")], default="male"
    )
    is_adult = fields.Boolean(compute="_compute_is_adult", store=True)
    report_issue_id = fields.Many2one(comodel_name='hotel.report.issue')

    @api.depends("first_name", "middle_name", "last_name")
    def _compute_full_name(self):
        for record in self:
            if record.middle_name == False:
                record.full_name = (
                    (record.first_name if record.first_name else " ")
                    + " "
                    + (record.last_name if record.last_name else " ")
                )
            else:
                record.full_name = (
                    (record.first_name if record.first_name else " ")
                    + " "
                    + (record.middle_name if record.middle_name else " ")
                    + " "
                    + (record.last_name if record.last_name else " ")
                )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals["guest_id"] = self.env["ir.sequence"].next_by_code(
                "hotel.guest.sequence"
            )
            if vals["middle_name"] == False:
                self.env["res.partner"].create(
                    {
                        "name": vals["first_name"] + " " + vals["last_name"],
                        "phone": vals["phone"],
                    }
                )
            else:
                self.env["res.partner"].create(
                    {
                        "name": vals["first_name"] + " " + vals["middle_name"] + " " + vals["last_name"],
                        "phone": vals["phone"],
                    }
                )
        res = super().create(vals_list)
        print(vals_list)
        print(res)
        return res

    @api.depends("age")
    def _compute_is_adult(self):
        if self.age <= 18:
            self.is_adult = False
        else:
            self.is_adult = True

    @api.constrains('age')
    def _check_age(self):
        if self.age <= 0:
            raise UserError("Age can not be lesser or equel to 0")

    def action_add_mamber(self):
        print(self.default_get(list(self._fields.keys())))

    @api.constrains('phone', 'aadhar_id')
    def _check_aadhar_phone(self):
        if len(self.phone) != 10:
            raise ValidationError("Phone number must be 10 digit")
        if len(self.aadhar_id) != 12:
            raise ValidationError("Aadhar id must be 12 digit number")
