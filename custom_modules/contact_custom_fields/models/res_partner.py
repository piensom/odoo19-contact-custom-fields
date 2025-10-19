# -*- coding: utf-8 -*-
from odoo import models, fields


class ResPartner(models.Model):
    _inherit = 'res.partner'

    customer_rating = fields.Selection(
        selection=[
            ('1', '⭐'),
            ('2', '⭐⭐'),
            ('3', '⭐⭐⭐'),
            ('4', '⭐⭐⭐⭐'),
            ('5', '⭐⭐⭐⭐⭐'),
        ],
        string='Customer Rating',
        help='Rate this customer from 1 to 5 stars',
        tracking=True,
    )

    preferred_contact_method = fields.Selection(
        selection=[
            ('email', 'Email'),
            ('phone', 'Phone'),
            ('whatsapp', 'WhatsApp'),
        ],
        string='Preferred Contact Method',
        help='Preferred method to contact this customer',
        tracking=True,
    )

    vip_customer = fields.Boolean(
        string='VIP Customer',
        default=False,
        help='Mark as VIP customer for special treatment',
        tracking=True,
    )
