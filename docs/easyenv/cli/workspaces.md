<!-- Source: https://easyenv.io/docs/cli/workspaces -->
<!-- Saved: 2026-12-17 -->

# Manage labs from the CLI

Create, start, stop and delete labs without leaving your terminal. Useful for scripted demos, CI integration tests, and quick sanity checks.

A lab is a `workspace` to the CLI, and `ws` is short for it. Commands that act on one lab take its id, the one in the lab's console address.

## List labs
```sh
easyenv ws list
easyenv ws list --status active --search review

# JSON output for scripts
easyenv ws list --output json
```

## Create
```sh
# From a template, started and waited for
easyenv workspace create --template python-dev-single --name review-pr-1284 --ttl 8h --wait

# From a single recipe, without --wait (created, not started)
easyenv workspace create --base ubuntu_24_04 --name scratch --ttl 2h
easyenv ws start <workspace-uuid>

# From a YAML spec
easyenv workspace create -f workspace.yml --wait
```

Pass exactly one of `--template`, `--base` (one machine from one recipe) or `-f`. Templates and recipes are looked up by UUID first, then by name; list them with `easyenv template list` and `easyenv recipe list`.

- `--wait` starts the lab, waits until every machine is active and prints the SSH details. Without it the lab is created `not_started` and you start it with `easyenv ws start <uuid>`.
- `--ttl` takes minutes, hours or days: `30m`, `2h`, `1d`. Seconds are not accepted.
- `--dry-run` resolves everything and prints the request body without sending it.

## Inspect
```sh
easyenv ws get <workspace-uuid>
easyenv ws get <workspace-uuid> --output json

# Stream lab, machine and stack status until Ctrl-C
easyenv ws watch <workspace-uuid>
```

`get` lists each machine with its status and the commands that reach it.

## Stop and start
```sh
easyenv ws stop    <workspace-uuid>
easyenv ws start   <workspace-uuid>
easyenv ws restart <workspace-uuid>

# Give it more time before the TTL runs out
easyenv ws extend <workspace-uuid> --duration 2h
```

## Delete
```sh
# With confirmation
easyenv ws delete <workspace-uuid>

# Skip the prompt (use carefully in scripts)
easyenv ws delete <workspace-uuid> --force
```

## SSH into a machine

Machines are reached through the EasyEnv connection broker: the box dials out, so there is no VPN, no DNS and no public port. SSH works per machine:
```sh
# Find the machine UUIDs
easyenv machine list -w <workspace-uuid>

# Interactive shell
easyenv machine ssh <machine-uuid>

# One command, with the remote exit code passed through
easyenv machine exec <machine-uuid> -- uname -a
```

See [Manage machines from the CLI](https://easyenv.io/docs/cli/machines) for port forwarding, file copy, and plain `ssh` through a ProxyCommand.

## Members

List who a lab is shared with, and their access. Adding and removing people stays in the dashboard (see [Sharing and members](https://easyenv.io/docs/workspaces/sharing)).
```sh
easyenv ws members <workspace-uuid>
```

## Project labs

Commit a `.easyenv/workspace.yml` to a repo and the `here` commands find its lab from any directory inside it:
```sh
easyenv here up --wait 10m          # create or reuse the lab
easyenv here sync                   # rsync the project onto the machine
easyenv here run --cmd "make test"  # sync, then run a command there
easyenv here expose                 # forward the ports listed in workspace.yml
easyenv here ssh                    # shell on the first machine
easyenv here down --force           # stop and delete it
```
