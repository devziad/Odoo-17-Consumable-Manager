# Contributing

Thanks for helping improve Consumable Manager for Odoo 17.

## Before proposing a change

- Check that the change targets Odoo 17 and does not rely on Enterprise-only modules unless the dependency is clearly documented.
- Keep changes limited to this addon. Do not patch Odoo core.
- Preserve the existing access rules and deletion safeguards. Explain behavior changes that affect data or permissions.
- Update both README files when user-facing behavior changes.
- Update CHANGELOG.md with user-visible changes.

## Pull request checklist

- Explain the problem and expected behavior.
- Include reproducible steps and screenshots for UI changes when useful.
- Identify database migration or upgrade implications.
- Describe the manual checks performed. Do not state that automated tests passed unless they were actually run.
- Do not include production database dumps, filestore data, credentials, tokens, customer data, or generated cache files.

## Development validation

Use a disposable Odoo 17 database and a backup before testing bulk operations, archiving, deletion, or module upgrades. Check both Inventory Manager and authorized internal-user access paths. Confirm that standard Odoo product, stock, and history behavior remains intact.
