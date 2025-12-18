# -*- coding: utf-8 -*-
{
    "name": "Leave Salary Rules (White/Blue Collar)",
    "summary": "Payroll structures and salary rules for leave settlement and short leave",
    "version": "17.0.1.0.0",
    "category": "Human Resources/Payroll",
    "license": "LGPL-3",
    "author": "Custom",
    "depends": [
        "hr_contract",
        "hr_payroll",
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/hr_contract_views.xml",
        "data/hr_payroll_leave_salary_rules.xml",
    ],
    "installable": True,
    "application": False,
}
