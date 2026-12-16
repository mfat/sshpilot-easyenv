<!-- Source: https://easyenv.io/docs/workspaces/sharing -->
<!-- Saved: 2026-12-17 -->

# Sharing and members

Who can open a lab and what they can do in it: the roles, adding people when you create the lab or later from Details, and the Invite Link for people outside your account.

## Roles

| Field | Type | What it does |
| --- | --- | --- |
| Owner |  | Whoever created the lab. Full control. |
| Admin |  | Full control, including members. For members of your account. |
| Collaborator |  | Edits and runs the machines: terminals, files, port view, AI. |
| Viewer |  | Read-only access. |

People outside your account (guests) join as Collaborator or Viewer, never Admin.

## Add people when you create a lab

In step 3 of the wizard, **Members & access** has an email field with a role beside it (Collaborator unless you change it). Type an email, pick the role and click **Invite**. Below are the people who have access already: you as Owner, and everyone in the account.

## Details and the Members tab

**Details** in the card's menu opens the lab in a dialog with four tabs: **Overview** (time left, when it started and ends, its machines and stacks), **Monitoring**, **Members** and **Info**. The lab's options menu is in its corner, and **Open console** at the bottom.
dashboard.easyenv.io/engineering/acme/labs[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/details-overview.webp)Details, Overview: how much time is left. Below it, the lab's machines and stacks.

Its **Members** tab lists who is in the lab and with which role. To add people to a running lab, use the Invite Link below.
dashboard.easyenv.io/engineering/acme/labs[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/details-members.webp)The Members tab: who is in the lab, with which role.

## Invite Link

To let someone into a running lab now, often someone outside your account, use **Invite Link** in the card's menu (running labs only). The **Invite** dialog has two tabs:

- **Link**: pick the **Access level** (Collaborator or Viewer) and the **Link type**, **Single use** or **Reusable**, click **Generate link** and copy it. The links you made are listed below, each with a copy and a delete button.
- **Email**: type an address, pick the access and click **Send invite**.
dashboard.easyenv.io/engineering/acme/labs[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/invite-link.webp)Invite, Link tab. A Single use link expires after the first person joins; a Reusable one works until you delete it.

## Change a role or remove someone

While the lab is Not Started, open **Edit** and its **Finalize** tab: in **Members & access**, click a person's role to change it or to remove them.
