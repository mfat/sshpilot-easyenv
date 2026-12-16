<!-- Source: https://easyenv.io/docs/workspaces/machines-recipes -->
<!-- Saved: 2026-12-17 -->

# Machines, recipes and stacks

A machine is built from a recipe and carries stacks. How to choose them, add a stack to a running machine, open its ports (editor, desktop, web apps) and find out why a machine failed.

## Recipes

A recipe is what a machine is built from: an operating system (Ubuntu 26.04, 24.04 and 22.04, Rocky Linux, Debian), or an operating system with a service set up (PostgreSQL, Docker, Grafana, MinIO, an AI model and many more). You pick it in the first step of the [Add a Machine](https://easyenv.io/docs/workspaces/create#add-machine-modal) dialog. The full list is in the [catalog](https://easyenv.io/catalog).

## Stacks

A stack is a tool on top of the recipe: a language, an editor, Claude, a Docker image, a desktop. Add stacks when you build the machine (step 2 of the Add a Machine dialog), or later to a running machine from the console. A stack with settings shows them under **Added** once you pick it.

### The stack catalog

| Field | Type | What it does |
| --- | --- | --- |
| Python, Node.js, TypeScript, Go, Rust, Java, Kotlin, Ruby, PHP, C / C++ | languages | The language and its usual tools, at the version you pick. |
| GitHub | code | Clones a repository onto the machine when it starts. |
| Claude | AI | The Claude Code CLI. Run `claude` on the machine: it runs on your EasyEnv AI credits, with no sign-in. |
| VS Code | editor | VS Code in the browser, opened from the port view. |
| Desktop | desktop | A Linux desktop streamed to your browser. Ubuntu 26.04 machines only. |
| Bash, Zsh | shell | The shell, with a snippet of yours added to its rc file. |
| Ansible | script | Runs a playbook you write on the machine. |
| Docker Image, Dockerfile, Docker Compose | containers | Pulls and runs images, builds a Dockerfile, or brings up a compose file. |
| Commands | terminal | Your own entries in the terminal command menu. Nothing runs on the machine. |
| Ports | port view | Extra entries in the port view, for a service on a port the recipe does not declare. |
| Helm, Kustomize, ArgoCD, FluxCD, Traefik, cert-manager, Longhorn, Cilium, Calico, Kubernetes Gateway API, Istio Ingress Gateway, Prometheus + Grafana, k9s | Kubernetes | Greyed out unless the machine is a Kubernetes recipe (such as K3s); then installed into the cluster. |

### A desktop on a machine

The **Desktop** stack puts XFCE, i3 or GNOME Flashback on an Ubuntu 26.04 machine and streams it to your browser; its setting picks which. It needs about 1.5 GB of memory on top of the recipe, so raise the machine's memory in Resources. Once the lab runs, open the desktop from the port view. The XFCE Desktop and GNOME Flashback Desktop templates in step 1 come with it.

## Add a stack in the console

To add a tool to a machine that is already running, open the lab's console and click **Stacks (install on this box)**, the layers icon in the machine's toolbar. **Apply stack** opens on its **Catalog**: a search field, filter chips and every stack, with the (i) on a tile describing it. **Applied** lists what the machine has already. Pick a stack, fill in its settings and apply it; its install log shows in the dialog.
dashboard.easyenv.io/console/acme/workspace/checkout-api[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/stacks-dialog.webp)The Stacks dialog adds a stack to a running machine, with no rebuild.

## Open a port: the port view

Each machine's toolbar in the console has the port view button, named after what is open, such as **Editor**. Its menu lists the editor, the terminal and every web port the recipe and stacks declare, such as VS Code, Jupyter or the desktop. Pick one to open it in the pane, or open a port of your own from the same menu.
dashboard.easyenv.io/console/acme/workspace/checkout-api[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/port-view-menu.webp)The port view menu of a Python Dev Env machine: the editor, the terminal, Jupyter and a port of your own.

To keep a port that no recipe declares in the menu, add the **Ports** stack. The rest of the console is in [the lab console](https://easyenv.io/docs/console/workspace).

## Stack, recipe or template?

- **One tool on one machine**: a stack.
- **A service that is the point of the machine** (a database, a cluster): the recipe for it.
- **The same machines every time**: save the lab as a [template](https://easyenv.io/docs/workspaces/templates), so nobody has to remember the stacks.

## Audit

A terminated or failed lab's card has **Audit**: what happened in the lab, with what each machine did while it was built. Start there when a machine Failed or a stack did not appear.

## From the CLI
```sh
easyenv stack add \
  --workspace <lab-uuid> \
  --machine <machine-uuid> \
  --recipe docker \
  --var image=nginx:latest
```

See the [CLI reference](https://easyenv.io/docs/cli/reference#stack).
