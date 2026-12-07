from odoo import _, fields, models
from odoo.exceptions import AccessError, UserError


class ConsumableManagerSettings(models.TransientModel):
    _name = "consumable.manager.settings"
    _description = "Consumable Product Manager Access Settings"

    authorized_user_ids = fields.Many2many(
        "res.users",
        string="Employees Allowed to Use the Module",
        domain=[("share", "=", False), ("active", "=", True)],
        help="These internal users can open Consumable Manager and run its operations.",
    )

    def _check_manager_access(self):
        if not self.env.user.has_group("stock.group_stock_manager"):
            raise AccessError(_("Only Inventory Managers can change module access."))

    def default_get(self, fields_list):
        values = super().default_get(fields_list)
        if "authorized_user_ids" in fields_list:
            group = self.env.ref(
                "consumable_storable_manager.group_consumable_manager_user"
            ).sudo()
            active_internal_users = group.users.filtered(
                lambda user: user.active and not user.share
            )
            values["authorized_user_ids"] = [(6, 0, active_internal_users.ids)]
        return values

    def action_save(self):
        self.ensure_one()
        self._check_manager_access()
        users = self.authorized_user_ids
        if users.filtered(lambda user: user.share or not user.active):
            raise UserError(_("Only active internal users can be granted module access."))

        group = self.env.ref(
            "consumable_storable_manager.group_consumable_manager_user"
        ).sudo()
        group.write({"users": [(6, 0, users.ids)]})
        return {"type": "ir.actions.act_window_close"}
