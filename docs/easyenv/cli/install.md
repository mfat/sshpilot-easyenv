<!-- Source: https://easyenv.io/docs/cli/install -->
<!-- Saved: 2026-12-17 -->

# Install the CLI

Install the easyenv CLI with one line on macOS, Linux or Windows, then sign in from the dashboard's Command line page. It is a single static Go binary; releases and the install scripts live at github.com/donedeploy/easyenv-cli.

## The Command line page

The quickest start is in the dashboard: open the profile menu (your name at the bottom of the sidebar) and click **Command line**. The page takes you through three steps, with every command ready to copy:

1. **Install**: the install line for *macOS and Linux* or *Windows*. Run it again to upgrade.
2. **Sign in**: **Generate token** makes your personal service token and fills it into the `easyenv auth login` command. The token belongs to you, not to one account.
3. **Pick an account**: choose the account and copy the `easyenv account use` command for it.

Below the steps, *Commands you will use* lists the everyday commands (click one to copy it), and *In CI and scripts* shows the two environment variables a pipeline needs instead of a login.
dashboard.easyenv.io/connect/cli[ (opens the full-size picture)](https://easyenv.io/static/docs/cli/command-line.webp)Command line, from the profile menu. Generate token puts your token into the login command for you.

## Source of truth

Pre-built CLI binaries, the canonical install manual, and the issue tracker all live in one place on GitHub:

## Install

On macOS and Linux:
```sh
curl -fsSL https://get.easyenv.io/cli | sh
```

On Windows, in PowerShell:
```powershell
irm https://get.easyenv.io/cli.ps1 | iex
```

Both install the latest release. The script picks the build for your OS and CPU, checks it against the release's `checksums.txt` and stops if it does not match, then puts `easyenv` in `/usr/local/bin` (with `sudo` only when it has to) or, without `sudo`, in `~/.local/bin`. On Windows it goes to `$HOME\bin`, which is added to your user `Path` once. The scripts are [install.sh](https://github.com/donedeploy/easyenv-cli/blob/main/install.sh) and [install.ps1](https://github.com/donedeploy/easyenv-cli/blob/main/install.ps1) in the CLI repo, if you want to read them first. To install a particular release, set `EASYENV_VERSION`:
```sh
curl -fsSL https://get.easyenv.io/cli | EASYENV_VERSION=0.6.0 sh
```

To do it by hand instead, each release on [github.com/donedeploy/easyenv-cli/releases](https://github.com/donedeploy/easyenv-cli/releases) has a bare binary per platform (`easyenv_<version>_linux_amd64`, `linux_arm64`, `darwin_amd64`, `darwin_arm64`, `windows_amd64.exe`), the same binary in a `.tar.gz` or `.zip`, and a `checksums.txt`. Download the one for your OS and architecture, make it executable, and put it on your `PATH` as `easyenv`.

The commands that reach a machine use your local OpenSSH client, which macOS, Linux and Windows 10+ already ship; `machine sync` and `here sync` also need `rsync`. Nothing else: no VPN client and no `sshpass`.

## Verify the install
```sh
$ easyenv --version
easyenv version 0.6.1 (commit a3f8c2d, built 2026-11-12)

$ easyenv --help
Available Commands:
  account     List, switch, and inspect EasyEnv.io accounts.
  auth        Manage CLI credentials (login, logout, whoami, token).
  here        Project shortcuts that act on .easyenv/workspace.yml in cwd.
  machine     Manage machines inside a workspace (lifecycle + I/O).
  status      Show server reachability and which account is in use.
  workspace   Manage workspaces.
  ...
```

The CLI still calls a lab a `workspace` (or `ws`): the commands are older than the name Lab, and scripts depend on them.

## Shell completion

The CLI ships with completion scripts for bash, zsh, fish, and PowerShell.
```sh
# zsh (one-off)
source <(easyenv completion zsh)

# zsh (persistent)
easyenv completion zsh > "${fpath[1]}/_easyenv"

# bash
easyenv completion bash > /etc/bash_completion.d/easyenv

# fish
easyenv completion fish > ~/.config/fish/completions/easyenv.fish
```

## Upgrade

Run the install line again: it replaces the `easyenv` already on your `PATH` where it is, so you never end up with two copies. The CLI checks for a newer release at most once a day and, when there is one, prints a one-line notice on stderr after the command finishes. It never checks in CI; set `EASYENV_NO_UPDATE_CHECK=1` to turn it off anywhere else.

File issues and feature requests at [github.com/donedeploy/easyenv-cli/issues](https://github.com/donedeploy/easyenv-cli/issues).
