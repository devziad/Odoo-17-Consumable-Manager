from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError


class ConsumableManagerWizard(models.TransientModel):
    _name = "consumable.manager.wizard"
    _description = "Manage Consumable Products"

    operation = fields.Selection(
        [("copy", "Copy as Storable"), ("archive", "Archive"), ("delete", "Delete permanently")],
        required=True,
        readonly=True,
    )
    product_tmpl_ids = fields.Many2many(
        "product.template",
        relation="consumable_manager_wizard_source_rel",
        column1="wizard_id",
        column2="product_tmpl_id",
        string="Selected Products",
        readonly=True,
    )
    result_product_tmpl_ids = fields.Many2many(
        "product.template",
        relation="consumable_manager_wizard_result_rel",
        column1="wizard_id",
        column2="product_tmpl_id",
        string="Storable Copies",
        readonly=True,
    )
    selected_count = fields.Integer(compute="_compute_selected_count")
    tracking = fields.Selection(
        [("none", "No Tracking"), ("lot", "By Lots"), ("serial", "By Unique Serial Number")],
        string="Tracking on the new products",
        default="none",
        required=True,
    )
    archive_sources = fields.Boolean(
        string="Archive originals after successful copies",
        help="Only successfully copied originals will be archived.",
    )
    confirm_delete = fields.Boolean(
        string="I understand permanent deletion cannot be undone",
    )
    result_message = fields.Text(readonly=True)

    @api.depends("product_tmpl_ids")
    def _compute_selected_count(self):
        for wizard in self:
            wizard.selected_count = len(wizard.product_tmpl_ids)

    def _check_access(self):
        if not (
            self.env.user.has_group("stock.group_stock_manager")
            or self.env.user.has_group(
                "consumable_storable_manager.group_consumable_manager_user"
            )
        ):
            raise AccessError(_("You are not allowed to use Consumable Product Manager."))

    def action_view_copies(self):
        self.ensure_one()
        self._check_access()
        products = self.result_product_tmpl_ids.exists()
        if not products:
            raise UserError(_("There are no storable copies to open."))
        return {
            "type": "ir.actions.act_window",
            "name": _("Storable Copies"),
            "res_model": "product.template",
            "view_mode": "tree,form",
            "domain": [("id", "in", products.ids)],
            "context": {"active_test": False},
        }

    @staticmethod
    def _unique_internal_reference(variant, source, index):
        Product = variant.env["product.product"].with_context(active_test=False)
        base = variant.default_code or source.default_code
        if not base:
            base = "CSM-%05d-V%02d" % (source.id, index)
        candidate = "%s-ST" % base
        suffix = 1
        while Product.search_count(
            [("default_code", "=", candidate), ("id", "!=", variant.id)]
        ):
            suffix += 1
            candidate = "%s-ST-%s" % (base, suffix)
        return candidate

    def _copy_as_storable(self, source):
        Link = self.env["consumable.manager.link"]
        existing = Link.search(
            [("source_product_tmpl_id", "=", source.id)], limit=1
        )
        if existing and existing.target_product_tmpl_id.exists():
            return existing.target_product_tmpl_id, False
        if existing:
            existing.sudo().unlink()

        target = source.sudo().copy(
            default={
                "type": "product",
                "detailed_type": "product",
                "tracking": self.tracking,
                "active": True,
            }
        )
        for index, variant in enumerate(target.product_variant_ids, start=1):
            variant.write(
                {
                    "barcode": False,
                    "default_code": self._unique_internal_reference(variant, source, index),
                }
            )
        Link.create(
            {
                "source_product_tmpl_id": source.id,
                "target_product_tmpl_id": target.id,
                "source_name": source.display_name,
                "source_default_code": source.default_code,
                "target_name": target.display_name,
                "tracking": self.tracking,
            }
        )
        return target.with_env(self.env), True

    def _referenced_by_business_records(self, source):
        variants = source.with_context(active_test=False).product_variant_ids
        checks = [
            ("stock.move", "product_id", variants.ids, _("stock movements")),
            ("stock.move.line", "product_id", variants.ids, _("detailed stock operations")),
            ("stock.quant", "product_id", variants.ids, _("stock quantities")),
            ("stock.lot", "product_id", variants.ids, _("lot or serial records")),
            ("stock.valuation.layer", "product_id", variants.ids, _("inventory valuation layers")),
            ("stock.scrap", "product_id", variants.ids, _("scrap records")),
            ("sale.order.line", "product_id", variants.ids, _("sales order lines")),
            ("purchase.order.line", "product_id", variants.ids, _("purchase order lines")),
            ("account.move.line", "product_id", variants.ids, _("invoice or journal lines")),
            ("pos.order.line", "product_id", variants.ids, _("POS order lines")),
            ("mrp.production", "product_id", variants.ids, _("manufacturing orders")),
            ("mrp.bom", "product_tmpl_id", source.ids, _("bills of materials")),
            ("mrp.bom.line", "product_id", variants.ids, _("bill of materials components")),
            ("maintenance.equipment", "product_id", variants.ids, _("maintenance equipment records")),
            ("quality.check", "product_id", variants.ids, _("quality checks")),
            ("repair.order", "product_id", variants.ids, _("repair orders")),
        ]
        references = []
        for model_name, field_name, record_ids, label in checks:
            if not record_ids or model_name not in self.env.registry.models:
                continue
            model = self.env[model_name].sudo().with_context(active_test=False)
            if field_name not in model._fields:
                continue
            if model.search_count([(field_name, "in", record_ids)]):
                references.append(label)
        return references

    def _delete_source(self, source):
        references = self._referenced_by_business_records(source)
        if references:
            raise UserError(
                _(
                    "This product is linked to existing business history (%s). "
                    "It cannot be permanently deleted safely. Archive it instead."
                )
                % ", ".join(references)
            )
        source.sudo().unlink()

    def action_apply(self):
        self.ensure_one()
        self._check_access()
        sources = self.product_tmpl_ids.filtered(lambda product: product.type == "consu")
        if not sources:
            raise UserError(_("No Consumable products remain in the selection."))
        if self.operation == "delete" and not self.env.user.has_group(
            "stock.group_stock_manager"
        ):
            raise AccessError(_("Only Inventory Managers can permanently delete products."))
        if self.operation == "delete" and not self.confirm_delete:
            raise UserError(_("Confirm that you understand permanent deletion cannot be undone."))

        succeeded = 0
        skipped = 0
        failures = []
        result_products = self.env["product.template"]
        for source in sources:
            source_name = source.display_name
            outcome = None
            target = self.env["product.template"]
            try:
                with self.env.cr.savepoint():
                    if self.operation == "copy":
                        target, created = self._copy_as_storable(source)
                        if self.archive_sources:
                            source.sudo().write({"active": False})
                        outcome = "created" if created else "skipped"
                    elif self.operation == "archive":
                        source.sudo().write({"active": False})
                        outcome = "completed"
                    elif self.operation == "delete":
                        self._delete_source(source)
                        outcome = "completed"
            except Exception as error:
                failures.append("%s: %s" % (source_name, str(error).strip()))
                continue
            if outcome == "created" or outcome == "completed":
                succeeded += 1
            elif outcome == "skipped":
                skipped += 1
            if self.operation == "copy" and target:
                result_products |= target

        lines = [
            _("Operation: %s") % dict(self._fields["operation"].selection).get(self.operation),
            _("Completed: %s") % succeeded,
        ]
        if skipped:
            lines.append(_("Already copied and skipped: %s") % skipped)
        if failures:
            lines.append(_("Could not process: %s") % len(failures))
            lines.extend(failures[:12])
            if len(failures) > 12:
                lines.append(_("And %s more. Review product access and history.") % (len(failures) - 12))
        self.result_message = "\n".join(lines)
        self.result_product_tmpl_ids = [(6, 0, result_products.ids)]
        return {
            "type": "ir.actions.act_window",
            "name": _("Operation Results"),
            "res_model": self._name,
            "res_id": self.id,
            "view_mode": "form",
            "target": "new",
        }
