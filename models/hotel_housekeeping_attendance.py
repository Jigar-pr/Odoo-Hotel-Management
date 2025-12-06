from odoo import fields, models, api

class HousekeepingAttendance(models.Model):
    _name = 'hotel.housekeeping.attendance'
    _description = 'Housekeeping Staff Attendance'
    _rec_name = "staff_id"

    staff_id = fields.Many2one(comodel_name='hotel.housekeeping.staff', string="Staff", required=True)
    check_in = fields.Datetime("Check-In Time")
    check_out = fields.Datetime("Check-Out Time")
