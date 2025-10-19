# -*- coding: utf-8 -*-
{
    'name': 'Contact Custom Fields',
    'version': '19.0.1.0.0',
    'category': 'Contacts',
    'summary': 'Add custom fields to contacts (Customer Rating, Preferred Contact Method, VIP Customer)',
    'description': """
        This module adds custom fields to the contact form:
        - Customer Rating (1-5 stars)
        - Preferred Contact Method (Email, Phone, WhatsApp)
        - VIP Customer (checkbox)
    """,
    'author': 'Piensom S.A.',
    'website': 'www.piensom.com',
    'license': 'LGPL-3',
    'depends': ['base', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_views.xml',
    ],
    'images': ['static/description/icon.png'],
    'installable': True,
    'application': False,
    'auto_install': False,
}
