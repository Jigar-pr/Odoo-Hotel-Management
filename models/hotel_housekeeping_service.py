from odoo import fields, models, api

class HotelHousekeepingService(models.Model):
    _name = 'hotel.housekeeping.service'
    _description = 'Housekeeping Maintenance Service'
    _rec_name = "name"

    name = fields.Char(required=True)
    date = fields.Date("Service Date", required=True)
    staff_ids = fields.Many2many(comodel_name='hotel.housekeeping.staff', string="Staff Assigned")
    maintenance_type_id = fields.Many2one('hotel.maintenance.type', string="Maintenance Type")
    room_id = fields.Many2one('hotel.room', string="Room")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed')
    ], default='draft', string="Status")
