from odoo import _, fields, models
from odoo.exceptions import AccessError, UserError


class ProductTemplate(models.Model):
    _inherit = "product.template"

    consumable_manager_copy_ids = fields.One2many(
        "consumable.manager.link",
        "source_product_tmpl_id",
        string="Consumable Manager Copy History",
        readonly=True,
    )

    def _check_consumable_manager_access(self):
        if not (
            self.env.user.has_group("stock.group_stock_manager")
            or self.env.user.has_group(
                "consumable_storable_manager.group_consumable_manager_user"
            )
        ):
            raise AccessError(_("You are not allowed to use Consumable Product Manager."))

    def _open_consumable_manager_wizard(self, operation):
        self._check_consumable_manager_access()
        products = self.filtered(lambda product: product.type == "consu")
        if not products:
            raise UserError(_("Select at least one Consumable product first."))
        context = dict(self.env.context)
        context.update(
            {
                "default_operation": operation,
                "default_product_tmpl_ids": [(6, 0, products.ids)],
                "active_model": "product.template",
                "active_ids": products.ids,
            }
        )
        return {
            "type": "ir.actions.act_window",
            "name": _("Manage Consumable Products"),
            "res_model": "consumable.manager.wizard",
            "view_mode": "form",
            "target": "new",
            "context": context,
        }

    def action_open_copy_wizard(self):
        return self._open_consumable_manager_wizard("copy")

    def action_open_archive_wizard(self):
        return self._open_consumable_manager_wizard("archive")

    def action_open_delete_wizard(self):
        return self._open_consumable_manager_wizard("delete")
