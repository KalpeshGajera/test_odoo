# -*- coding: utf-8 -*-

from odoo import fields, models


class HrContract(models.Model):
    _inherit = "hr.contract"

    x_collar_type = fields.Selection(
        selection=[
            ("white", "White Collar"),
            ("blue", "Blue Collar"),
        ],
        string="Collar Type",
        default="white",
        help=(
            "Used by payroll rules. Assumption: for White Collar, Contract Wage is the TOTAL salary; "
            "for Blue Collar, Contract Wage is the BASIC salary."
        ),
    )

    x_annual_leave_entitlement = fields.Selection(
        selection=[
            ("21", "21 Days"),
            ("30", "30 Days"),
        ],
        string="Annual Leave Entitlement",
        default="30",
        help="Used to decide the leave settlement threshold.",
    )

    x_has_company_car = fields.Boolean(
        string="Has Company Car",
        help="If enabled (White Collar), uses Accommodation/Others labels instead of Housing/Transportation.",
    )
