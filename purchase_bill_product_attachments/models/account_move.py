from odoo import models


class AccountMove(models.Model):
    _inherit = 'account.move'

    def _get_vendor_bill_product_attachments(self):
        self.ensure_one()
        return self.invoice_line_ids.mapped('product_id.product_tmpl_id.certification_attachment_ids')

    def _extract_attachment_ids_from_context(self, default_attachment_ids):
        attachment_ids = []
        if not default_attachment_ids:
            return attachment_ids

        for value in default_attachment_ids:
            if isinstance(value, int):
                attachment_ids.append(value)
                continue

            if not isinstance(value, (list, tuple)) or len(value) < 3:
                continue

            command, record_id, ids = value
            if command == 6 and isinstance(ids, list):
                attachment_ids.extend(ids)
            elif command == 4 and isinstance(record_id, int):
                attachment_ids.append(record_id)

        return attachment_ids

    def action_invoice_sent(self):
        result = super().action_invoice_sent()
        self.ensure_one()

        if self.move_type not in ('in_invoice', 'in_refund') or not isinstance(result, dict):
            return result

        attachments = self._get_vendor_bill_product_attachments()
        if not attachments:
            return result

        context = dict(result.get('context', {}))
        existing_attachment_ids = self._extract_attachment_ids_from_context(
            context.get('default_attachment_ids')
        )
        context['default_attachment_ids'] = [
            (6, 0, list(set(existing_attachment_ids + attachments.ids)))
        ]
        result['context'] = context
        return result
