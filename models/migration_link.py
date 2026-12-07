from odoo import fields, models


class ConsumableManagerLink(models.Model):
    _name = "consumable.manager.link"
    _description = "Consumable to Storable Copy Link"
    _order = "create_date desc, id desc"

    source_product_tmpl_id = fields.Many2one(
        "product.template", string="Original Consumable", ondelete="set null", index=True
    )
    target_product_tmpl_id = fields.Many2one(
        "product.template", string="Storable Copy", ondelete="set null", index=True
    )
    source_name = fields.Char(required=True, readonly=True)
    source_default_code = fields.Char(readonly=True)
    target_name = fields.Char(readonly=True)
    tracking = fields.Selection(
        [("none", "No Tracking"), ("lot", "By Lots"), ("serial", "By Unique Serial Number")],
        required=True,
        readonly=True,
    )
    created_by = fields.Many2one("res.users", default=lambda self: self.env.user, readonly=True)

    _sql_constraints = [
        (
            "source_product_tmpl_uniq",
            "unique(source_product_tmpl_id)",
            "A consumable can only have one active storable copy from this manager.",
        ),
    ]
