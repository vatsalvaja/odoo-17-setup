from odoo import models, fields


class CustomContact(models.Model):
    _name = 'custom.contact'
    _description = 'Custom Contact'

    name = fields.Char(string='Name', required=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    address = fields.Char(string='Address')
