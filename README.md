# Consumable Manager for Odoo 17

A focused Inventory addon for reviewing consumable products and managing their transition to storable products.

[![Odoo 17](https://img.shields.io/badge/Odoo-17.0-714B67?logo=odoo&logoColor=white)](https://www.odoo.com/)
[![License: LGPL-3](https://img.shields.io/badge/License-LGPL--3-blue.svg)](https://www.gnu.org/licenses/lgpl-3.0.html)
[![Category: Inventory](https://img.shields.io/badge/Category-Inventory-2C7A7B.svg)](https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/inventory.html)

[العربية](README.ar.md) · [Product overview](docs/Consumable_Manager_Overview.pptx) · [Changelog](CHANGELOG.md) · [GitHub publishing](PUBLISHING.md)

## What it does

Consumable Manager adds a dedicated Odoo application for working with products whose product type is Consumable. Permitted users can:

- Copy selected products to new Storable Product records.
- Choose no tracking, lot tracking, or unique serial tracking for the new products.
- Optionally archive source products after copying, or archive selected consumables separately.
- Permanently delete selected consumables only when addon reference checks and Odoo's own deletion rules allow it.
- Review copy history and open generated products from the completion screen.
- Let an Inventory Manager grant access to selected internal users.

The addon uses Odoo's product ORM and its own views. It does not replace standard Inventory product screens or move stock.

## Copy behavior and data boundaries

A copy retains product configuration through Odoo's normal product-copy behavior. The new record is set to Storable Product, receives the selected tracking mode, has variant barcodes cleared, and gets a unique internal reference based on the source reference with a -ST suffix. A history link records the source and resulting product and prevents the same source from being copied again through this workflow.

Copying a product does **not** copy stock quantities, quants, lots or serial numbers, stock moves, invoices, or historical transactions. The new product starts with zero stock. Record real stock using the normal receipt or inventory adjustment flow. Existing business documents continue to refer to the original product.

## Access model

| Role | Copy | Archive | Permanently delete | Manage user access |
| --- | --- | --- | --- | --- |
| Inventory Manager | Yes | Yes | Yes, subject to reference checks and Odoo rules | Yes |
| Authorized internal user | Yes | Yes | No | No |
| Other users | No | No | No | No |

Deletion is guarded by explicit confirmation and checks for known stock, accounting, sales, purchase, POS, manufacturing, maintenance, quality, and repair references. These checks are an additional safeguard, not a substitute for a backup or review of the target database.

## Large selections

The addon removes Odoo's configured active-ID selection cap from its Consumable Products list. This lets the list selection include large matching sets, including thousands of records, when the browser and server can handle them.

This changes the client-side selection limit only. It does not remove Odoo, proxy, worker, database, memory, or request-time limits. For very large queues, validate on a test database and process manageable batches if the server approaches its limits.

The list hides products that already have a copy-history link and consumable names containing “(copy)”. This is a name-based filter, so an unrelated consumable whose name contains that text will also be hidden.

## Requirements

- Odoo 17.0
- Standard Odoo Inventory module (technical dependency: stock)
- Python and JavaScript runtime provided by the Odoo 17 server

## Installation

1. Place the addon folder, named <code>consumable_storable_manager</code>, in a directory included in the Odoo addons path.
2. Restart Odoo and update the Apps list.
3. Install **Consumable Product Manager** from Apps.

For an already installed database, upgrade the module using the Odoo server's normal module-update procedure. For example, from the Odoo source directory:

    ./odoo-bin -c /path/to/odoo.conf -d DATABASE_NAME -u consumable_storable_manager --stop-after-init

Use the correct configuration file, database name, Python environment, and addons path for your deployment. Back up the database and filestore before upgrading a live system.

## Demo records

The manifest includes an optional demo XML file with clearly labeled sample products. Odoo loads demo records only when the database is created or the module is installed with demo data enabled. They are examples for a disposable test database, not production records.

## Upgrade and deployment notes

- Keep the technical addon directory name as <code>consumable_storable_manager</code>.
- Copy the complete addon directory, including the manifest, security, views, wizard, models, and static assets.
- Restart Odoo after changing Python or JavaScript source. Upgrade the module when its data files or model definitions change.
- Test upgrades and bulk operations against a recent database backup before production use.
- The addon does not include an automated test suite. Use the manual acceptance checklist in the repository when validating a deployment.

## Repository layout

    consumable_storable_manager/
    ├── demo/
    ├── models/
    ├── security/
    ├── static/src/js/
    ├── views/
    ├── wizard/
    ├── __manifest__.py
    ├── README.md
    └── README.ar.md

## License

This addon is published under the GNU Lesser General Public License, version 3 or later (LGPL-3), as declared in the Odoo manifest. See [LICENSE](LICENSE) for the full license text.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Report suspected security issues privately; see [SECURITY.md](SECURITY.md).
