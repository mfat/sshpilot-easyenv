# EasyEnv icons

Design material for future redesigns of the plugin. Nothing here ships in
the plugin package (`scripts/package.sh` lists what does).

Downloaded on 2026-12-16 from EasyEnv's own sources:

- `recipes/` (76 files): the logos the EasyEnv API gives each recipe
  (distributions, toolchains, databases...), from static.easyenv.io.
- `stacks/` (89 files): each stack's logo, from its `logo_url` on
  static.easyenv.io and the dashboard's `images/stacks/<name>.svg`.
- `site/` (32 files): the images on easyenv.io's home page and the
  dashboard's logo.
- `brand/`: EasyEnv's mark and wordmark (black, white, colour).

`manifest.json` maps every source URL to its file here, with the recipe or
stack it belongs to. Recipes share logos, so there are fewer files than
entries.

Not available: the AWS (LocalStack) + Terraform recipe's logo (404 at the source).

These are EasyEnv's and the respective projects' marks; they are kept here
for work on this plugin, not for reuse elsewhere.
