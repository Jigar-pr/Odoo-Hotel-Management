from odoo import models, fields

class HotelHousekeepingStaff(models.Model):
    _name = 'hotel.housekeeping.staff'
    _description = 'Hotel Housekeeping Staff'

    # employee_id = fields.Many2one('hr.employee', string="Employee", required=True)
    name = fields.Char(required=True)
    image = fields.Image()
    job_role = fields.Char(string="Role")
    is_active = fields.Boolean("Active", default=True)
    age = fields.Integer(required=True)
    address = fields.Text() 
