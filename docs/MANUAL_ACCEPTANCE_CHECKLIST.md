# Manual acceptance checklist

This checklist is a guide for validating a deployment. It is not an automated test report.

- Install or upgrade on a disposable Odoo 17 database with Inventory installed.
- Confirm the Consumable Manager menu is visible to an Inventory Manager.
- Grant access to one active internal user and confirm that user can copy and archive but cannot permanently delete.
- Confirm an unauthorized internal user cannot run manager actions.
- Copy a consumable with each tracking option and inspect its type, variants, tracking, barcode, internal reference, and history link.
- Confirm copied products start with zero stock and that no historical documents were copied.
- Confirm an already-copied source is hidden from the selection list and cannot be copied again through the wizard.
- Try deletion for unused consumables, then for records referenced by stock, accounting, sales, purchase, POS, manufacturing, maintenance, quality, and repair data where those apps are installed.
- Try a large selection in a non-production database and observe worker time, memory, and request limits.
- Confirm standard Products and Inventory workflows continue to work.
