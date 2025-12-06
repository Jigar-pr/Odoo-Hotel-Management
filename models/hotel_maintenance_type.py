from odoo import fields, models, api


class HotelMaintenanceType(models.Model):
    _name = 'hotel.maintenance.type'
    _description = 'Maintenance Type'

    name = fields.Char("Maintenance Name", required=True)
    staff_ids = fields.Many2many(comodel_name='hotel.housekeeping.staff', string="Assigned Staff")
    checklist = fields.Many2many(comodel_name="hotel.housekeeping.service", string="Checklist of Services")