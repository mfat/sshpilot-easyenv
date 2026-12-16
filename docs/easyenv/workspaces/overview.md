<!-- Source: https://easyenv.io/docs/workspaces/overview -->
<!-- Saved: 2026-12-17 -->

# Engineering Lab overview

A lab is one or more real Linux machines that start, run and stop together, with the people who can open them. This page covers the Labs page, the lab card, and what each status means.

## What a lab is

A lab has four parts:

- **Machines**: real Linux virtual machines. Each is built from a **recipe** (an operating system, or one with a service such as PostgreSQL already set up) and can carry **stacks** (tools on top, such as VS Code, Claude or a desktop).
- **Members**: the people who can open the lab, each with a role (Owner, Admin, Collaborator or Viewer).
- **Duration**: how long the lab runs once started. When it runs out, the lab stops on its own and shows as Terminated.
- **The console**: the page where you use the machines: a terminal for each, the port view (editor, desktop, any web port) and an AI pane.

## The Labs page

Pick **Engineering** in the product switcher at the top left, then **Labs** in the sidebar. Each card is one lab.
dashboard.easyenv.io/engineering/acme/labs[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/labs-list.webp)Labs in three states: a Running card offers Console and Stop, a Not Started card offers Start, a Terminated card offers Clone and Audit.

Across the top of the page:

- **Tabs**: **All**, **Labs**, **System Design** (see [System Design Lab](https://easyenv.io/docs/workspaces/system-design)), **Course labs** (labs opened from a course lesson), **Shared** (labs other people invited you to) and **Archived**.
- **Search** by title, **Filter** by status (Not Started, Running, Terminated) and **Sort** by name, status or newest.
- **Bulk Archive** and **New Lab** on the right.

## The lab card

- The status chip. A Terminated chip also shows how long the lab ran.
- The options menu (three dots): Details, Edit, Invite Link, Clone, Save as template and Archive, depending on the status. See [The options menu](https://easyenv.io/docs/workspaces/delete#options-menu).
- The title, how many recipes and stacks it has, who made it and when.
- The icons of its machines and stacks, and the buttons for its status.

## Statuses

The names below are the ones the card and the Details dialog show.

| Field | Type | What it does |
| --- | --- | --- |
| Not Started | waiting | Created, nothing running yet. The card offers Start. Only a Not Started lab can be edited. |
| Starting up | booting | The machines are booting and their recipes and stacks are being applied. |
| Running | up | Every machine is up. The card offers Console and Stop. |
| Terminated | ended | Stopped, by someone or because the duration ran out. The card offers Clone (a fresh copy) and Audit (what happened in it). |
| Failed | ended | A machine could not be built. Open Audit to see why, then Clone the lab to try again. |
| Archived | hidden | Moved out of the list into the Archived tab. Unarchive brings it back. |

## Plan limits

Your plan sets how many machines a lab can have, how big each can be and how long a lab can run. The wizard shows what is left (for example `2 of Unlimited machines used`) and stops you before you create a lab that is over the limit. See **Account** > **Plan & billing** and **Usage**.

## Where to next

- [Create a lab](https://easyenv.io/docs/workspaces/create) with the wizard.
- [Machines, recipes and stacks](https://easyenv.io/docs/workspaces/machines-recipes): what goes on a machine and how to reach it.
- [The lab console](https://easyenv.io/docs/console/workspace): terminals, port view and AI.
