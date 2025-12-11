from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'
    
    product_code = fields.Char(
        string='Product Code',
        help='Internal product code for company-specific identification',
        company_dependent=True,  # If you want different codes per company
        tracking=True,  # Track changes in chatter
        copy=False,  # Don't copy when duplicating records
    )