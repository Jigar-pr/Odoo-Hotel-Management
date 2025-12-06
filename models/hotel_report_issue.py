from odoo import fields, models, api

class HotelReportIssue(models.Model):
    _name = "hotel.report.issue"
    _description = "Hotel Report Issue"
    _rec_name = "guest_id"

    guest_id = fields.Many2one(comodel_name='hotel.guest')
    staff_id = fields.Many2one(comodel_name='hotel.housekeeping.staff')
    hotel_id = fields.Many2one(comodel_name='hotel.hotel')
    room_id = fields.Many2one(comodel_name='hotel.room', domain="[('hotel_id', '=', hotel_id)]")
    description = fields.Text()
    solution = fields.Text()
    status = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved')
    ], default="draft")


    def action_resolved(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Report Issue Resolved',
            'res_model': 'hotel.report.issue.resolve',
            'view_mode': 'form',
            'target': 'new'
        }

    def action_send_issue_request(self):
        self.status = 'in_progress'

    # def action_show_form_report(self):
    #     return {
    #         'type': 'ir.actions.act_window',
    #         'res_model': 'hotel.report.issue',
    #         'view_mode': 'form',
    #         'res_id': self.id,
    #         'target': 'new',
    #         'view_ids': "[(5, 0, 0), \
    #         (0, 0, {'view_mode': 'form', 'view_id': ref('hotel_show_report_issue_view_form')})]"
    #     }