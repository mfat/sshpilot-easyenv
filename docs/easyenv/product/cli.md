<!-- Source: https://easyenv.io/cli -->
<!-- Saved: 2026-12-17 -->

# EasyEnv from your terminal.

Start labs, SSH in, forward ports, copy files. One binary, one line to install.
[Read the docs](https://easyenv.io/docs)[View on GitHub](https://github.com/donedeploy/easyenv-cli)easyenv 0.6.1you@laptop:~$ curl -fsSL https://get.easyenv.io/cli | shInstalled easyenv 0.6.1you@laptop:~$ easyenv auth login --token ee_live_x4f...92aLogged in on https://api.easyenv.ioyou@laptop:~$ easyenv workspace create --template python-dev-single --name review-pr-1284 --ttl 8h --wait workspace: starting machines: provisioningWorkspace "review-pr-1284" is active.you@laptop:~$ easyenv machine ssh jyVah3lreasyenv@jyVah3lr:~$ dashboard.easyenv.io**Labs**Disks stay while a lab is stopped**review-pr-1284**Python Dev · 1 machine · from the CLIStops in 7h 58mActive**review-pr-1279**Python Dev · 1 machine · from CIStopped 2h agoStopped**helm-chart-test**Kubernetes · 1 machineStopped yesterdayStopped

The same labs as in the dashboard: a lab the CLI starts shows up here, and the other way round.

### Everything a lab needs, from the terminal

Sign in once, then start labs, get into them and stop them without opening the dashboard.
Sign in once. A service token from your profile, checked against the API before it is saved.A lab in one command. From a template, a recipe or a YAML file. It stops itself after a few hours.SSH, forward, copy. Through the EasyEnv broker: no VPN, no public port. Plain ssh, scp and VS Code Remote work too.Stop when idle. Stopping a lab stops the compute clock. The disks stay, so it starts where you left it.[Read the docs](https://easyenv.io/docs) CI · review-pr-1284**Pipeline**Passed in 3m 12s

- Lab up from .easyenv/workspace.yml41 s
- Repo synced to the box6 s
- make test, on the box2m 18s
- Lab down7 s

### A clean lab for every pull request

The CLI reads EASYENV_TOKEN and EASYENV_ACCOUNT, so a pipeline never logs in. Up, test, down.
One file in the repo. It tells the CLI which lab is the repo's. The CLI creates it, or reuses the one already running.The repo on the box. Copied over before anything runs.Quiet in CI. No update notice in the build log.[Engineering Labs](https://easyenv.io/engineering/lab) 

## The commands you use most.

One static binary for macOS, Linux and Windows, on the same labs as the dashboard. Every command has --help.
`$ easyenv here up`

Start the lab this repo names in .easyenv/workspace.yml, or reuse the one running.
`$ easyenv machine ssh <m>`

A shell on a machine, through the broker.
`$ easyenv machine port-forward <m> 8080`

A port on the machine, on your laptop.
`$ easyenv machine cp <src> <dst>`

Copy files to or from a machine.
`$ easyenv workspace create --template <t>`

A lab from a template, one recipe or a YAML file.
`$ easyenv workspace stop <ws>`

Stop a lab. The disks stay.

## Runs where you work.

Run the install script again to upgrade. The CLI tells you once a day at most when a newer release is out.
**macOS**

Apple silicon and Intel

The install script, or the binary from GitHub
**Linux**

amd64 and arm64

The install script, or the binary from GitHub
**Windows**

amd64

The PowerShell script, or the .exe from GitHub

## Install it in one line.

One command on macOS and Linux, one on Windows. Then start machines from your terminal.

macOS and Linux
`curl -fsSL https://get.easyenv.io/cli | sh`

Windows, in PowerShell
`irm https://get.easyenv.io/cli.ps1 | iex`[Read the docs](https://easyenv.io/docs)[View on GitHub](https://github.com/donedeploy/easyenv-cli)

Sending tests instead? Use [MCP](https://easyenv.io/mcp) or [the API](https://easyenv.io/docs).
