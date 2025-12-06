from odoo import fields, models

class HotelReportIssueResolve(models.TransientModel):
    _name = "hotel.report.issue.resolve"
    _description = "Hotel report issue resolved"

    solution = fields.Text(required=True)
    resolved_by = fields.Many2one(comodel_name='hotel.housekeeping.staff')

    def update_issue_resolve(self):
        active_id = self.env['hotel.report.issue'].browse(self.env.context['active_id'])
        active_id.solution = self.solution
        active_id.staff_id = self.resolved_by
        active_id.status = 'resolved'