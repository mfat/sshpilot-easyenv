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
- The live site wins over the saved copy. If a page looks out of date,
  fetch it again and update the file in the same change.
- The lab endpoints the plugin uses are the dashboard's, not the documented
  interview API, and can change without notice: when the docs say nothing,
  verify against the real API (read-only where possible) rather than
  guessing.
