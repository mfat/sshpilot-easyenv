# EasyEnv reference

EasyEnv's own documentation, saved as Markdown, so changes to the plugin can
be checked against what EasyEnv says its API, CLI and concepts are. Each
file starts with its source URL and the date its content last changed.

**Keeping it current:** `python3 scripts/refresh-easyenv-docs.py` fetches
every page again and rewrites only those whose content changed, so
`git diff` shows what EasyEnv changed (`--check` reports without writing).
The weekly workflow `.github/workflows/refresh-easyenv-docs.yml` runs it
every Monday and puts any change up for review: a pull request, or a branch
and an issue when Actions may not open pull requests. New pages in the API,
CLI and labs sections are listed in `NEW_PAGES.md`; add them to `PAGES` in
the script (or to `IGNORED`). The live site wins over a stale copy.

## API

- [api/overview.md](api/overview.md): base URL, the headers every request
  needs (`X-Service-Token`, `Account-ID`), JSON and pagination
  (`links.next`), the error shape, no webhooks.
- [api/authentication.md](api/authentication.md): getting a service token.

The documented API covers the interview flow. The lab calls the plugin uses
(`/v1/workspaces/`, `/boxes/`, `/v1/recipes/`, ...) are ones the dashboard
calls, which "can change without notice"; see the note in api/overview.md.

## CLI (shares its config file with the plugin)

- [cli/install.md](cli/install.md), [cli/auth.md](cli/auth.md)
- [cli/config.md](cli/config.md): `~/.config/easyenv/config.yaml` (or
  `$XDG_CONFIG_HOME/easyenv/config.yaml`), mode 0600, and the order:
  flag, then `EASYENV_SERVER` / `EASYENV_TOKEN` / `EASYENV_ACCOUNT`, then the
  file, then the default.
- [cli/workspaces.md](cli/workspaces.md), [cli/machines.md](cli/machines.md)
- [cli/reference.md](cli/reference.md): every command (for example
  `ws extend <uuid> --duration 2h`).

## Concepts and labs

- [concepts.md](concepts.md), [reference/glossary.md](reference/glossary.md):
  what a lab, machine, recipe, stack and template are.
- [workspaces/overview.md](workspaces/overview.md),
  [create](workspaces/create.md), [edit](workspaces/edit.md),
  [delete](workspaces/delete.md),
  [machines-recipes](workspaces/machines-recipes.md),
  [templates](workspaces/templates.md), [sharing](workspaces/sharing.md)
- [console/workspace.md](console/workspace.md): the dashboard's console for
  a lab (one per machine).

## MCP

- [ai-assistants/mcp.md](ai-assistants/mcp.md): the MCP server
  (`mcp.easyenv.io`) and what an assistant can do through it.
- [product/mcp.md](product/mcp.md) and [product/cli.md](product/cli.md): the
  product pages. They are marketing pages with interactive demos, so their
  text is rough; the docs pages above say the same things cleanly.
