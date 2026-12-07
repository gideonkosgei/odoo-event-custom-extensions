# -*- coding: utf-8 -*-
{
    'name': 'Event Custom Extensions',
    'version': '18.0.1.0.0',
    'summary': 'Events Custom Extensions',
    'description': """
        This module extends the Odoo Events module Capabilities.
    """,
    'category': 'Event',
    'author': 'Gideon Kosgei',
    'depends': ['base', 'event'],
    'data': [
        'security/ir.model.access.csv',
        'report/event_voucher_report.xml',
        'views/event_voucher_views.xml',
        'views/event_ticket_template.xml',
        'views/event_voucher_menu.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': False,
}
