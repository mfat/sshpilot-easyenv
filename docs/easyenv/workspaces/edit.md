<!-- Source: https://easyenv.io/docs/workspaces/edit -->
<!-- Saved: 2026-12-17 -->

# Edit a lab

Change a lab before it starts: its template, machines, stacks, resources, name, duration and members. Once a lab has started, add stacks from the console or clone it.

## When you can edit

Only while the lab is **Not Started**. The **Edit** item is in the card's menu for no other status: a machine that is already built is not rebuilt from a changed recipe.

## Open Edit Lab

1. 

Open the menu
Click the three dots on a Not Started card.
2. 

Click Edit
The **Edit Lab** page opens.
3. 

Change what you need and save
Click **Save Changes**. Start the lab from its card when you are ready.
dashboard.easyenv.io/engineering/acme/labs/payments-sandbox[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/edit-lab.webp)Edit Lab is the wizard again, as tabs you can move between, with Save Changes instead of Create.

## What you can change

- **Templates**: start again from another template. The page asks before it replaces the machines you have.
- **Machines**: add, duplicate, change or remove machines, with the same [Add a Machine](https://easyenv.io/docs/workspaces/create#add-machine-modal) dialog as the wizard.
- **Finalize**: the name, duration, cloud provider and members.

**Save as template**, next to Save Changes, saves the machines as a template without leaving the page.

## After the lab has started

- **Add a tool to a running machine**: open the console and use the Stacks button. See [Add a stack in the console](https://easyenv.io/docs/workspaces/machines-recipes#stacks-in-the-console).
- **Change the machines**: **Clone** the lab from its menu. Leave **Start the lab after cloning** off and the copy waits as Not Started, so you can edit it before it boots.
- **Let more people in**: send an [Invite Link](https://easyenv.io/docs/workspaces/sharing#invite-link).
