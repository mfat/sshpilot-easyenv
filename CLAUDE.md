# EasyEnv Labs plugin for sshPilot

## Reference: EasyEnv's own documentation

`docs/easyenv/` holds EasyEnv's documentation (API, CLI, concepts, labs,
MCP), saved as Markdown with the source URL at the top of each file. Start
from `docs/easyenv/README.md`.

- **During development:** read the relevant pages before changing anything
  that talks to EasyEnv or names its concepts: the API client
  (`easyenv_api.py`), the config file (`cli_config.py`, which the easyenv CLI
  shares), what a lab, machine, recipe, stack or template is, and how the
  dashboard behaves (for example its console per machine).
- **During review:** check the change against those pages: paths and
  headers, pagination, error handling, config-file locations and
  precedence, and the wording of EasyEnv concepts in the UI ("lab", not
  "workspace").
- The live site wins over the saved copy. Refresh it with
  `python3 scripts/refresh-easyenv-docs.py` (a weekly workflow does the same
  and puts changes up for review); a docs change that affects the plugin
  goes with the plugin change it needs.
- The lab endpoints the plugin uses are the dashboard's, not the documented
  interview API, and can change without notice: when the docs say nothing,
  verify against the real API (read-only where possible) rather than
  guessing.
