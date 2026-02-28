from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    certification_attachment_ids = fields.Many2many(
        'ir.attachment',
        'product_template_certification_attachment_rel',
        'product_tmpl_id',
        'attachment_id',
        string='License/Certification Attachments',
        help='Files such as licenses or certificates. They are attached automatically when emailing purchase bills containing this product.',
    )
