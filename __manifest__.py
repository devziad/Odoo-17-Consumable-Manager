{
    "name": "Consumable Product Manager",
    "summary": "Review consumables and safely copy, archive, or remove them",
    "version": "17.0.1.0.4",
    "category": "Inventory/Inventory",
    "license": "LGPL-3",
    "depends": ["stock"],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "views/product_template_views.xml",
        "views/manager_wizard_views.xml",
        "views/settings_views.xml",
        "views/migration_link_views.xml",
        "views/menu_views.xml",
    ],
    "demo": ["demo/demo_products.xml"],
    "assets": {
        "web.assets_backend": [
            "consumable_storable_manager/static/src/js/unlimited_list_view.js",
        ],
    },
    "application": True,
    "installable": True,
}
