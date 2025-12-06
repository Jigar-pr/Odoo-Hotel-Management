from odoo import fields, models, api

class HotelHousekeepingPlanning(models.Model):
    _name = 'hotel.housekeeping.planning'
    _description = 'Housekeeping Planning'
    _rec_name = "date"

    date = fields.Date("Date", required=True)
    shift = fields.Selection([
        ('morning', 'Morning'),
        ('evening', 'Evening'),
        ('night', 'Night')
    ], required=True)
    staff_ids = fields.Many2many(comodel_name='hotel.housekeeping.staff', string="Staff Assigned")
    room_ids = fields.Many2many('hotel.room', string="Rooms")
    maintenance_type_id = fields.Many2one('hotel.maintenance.type', string="Maintenance Type")
