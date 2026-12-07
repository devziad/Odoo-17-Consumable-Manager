# Publishing this addon on GitHub

## Create the repository

Create an empty GitHub repository named <code>consumable-storable-manager</code> (or another name you prefer). Do not ask GitHub to add a README, license, or .gitignore; those files are already included here.

## Push this folder

Open PowerShell in this folder and run:

    git init -b main
    git add .
    git commit -m "Initial release: Odoo 17 Consumable Manager"
    git remote add origin https://github.com/OWNER/REPOSITORY.git
    git push -u origin main

Replace OWNER and REPOSITORY with the actual account or organization and repository name. If Git asks for your name and email, configure the identity you use for GitHub before creating the commit.

## Publish a version

For a tagged release, create a GitHub Release from the matching source commit and use the manifest version as the tag, for example <code>17.0.1.0.4</code>. Summarize user-visible changes from CHANGELOG.md. Do not attach database dumps, filestore archives, production logs, credentials, or customer data.

## Install from a clone

Odoo identifies the addon from its technical folder name. Clone or copy the repository into the addons path using the folder name <code>consumable_storable_manager</code>, then follow the installation instructions in README.md.
