<!-- Source: https://easyenv.io/docs/workspaces/delete -->
<!-- Saved: 2026-12-17 -->

# Stop, archive and clean up

Stop a lab to end its machines and stop spending plan time. Archive it to take it off the list. Neither is final: Clone a stopped lab, Unarchive an archived one.

## Stop or archive

There is no delete. A lab ends in one of two ways:

| Field | Type | What it does |
| --- | --- | --- |
| Stop | running labs | Ends the machines and stops spending plan time. The lab shows as Terminated; Clone makes a fresh copy, Audit shows what happened in it. |
| Archive | labs not running | Takes the lab off the list into the Archived tab. Unarchive brings it back as it was. |

## Stop a lab

Click **Stop** on a running lab's card. A dialog asks you to confirm: **Stop lab** ends it, **Go back** leaves it running.
dashboard.easyenv.io/engineering/acme/labs[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/stop-dialog.webp)Stop lab? Running processes end, so save or push your work first.

## When the duration runs out

A lab stops on its own when its duration runs out, and the card shows **Terminated** with the time it ran (for example `Terminated 13m`). You set the duration in step 3 of the wizard; from the CLI you can give a running lab more time (see below).

## The options menu

The three dots on a card open its menu. What it holds depends on the status: Edit only for a Not Started lab, Invite Link only for a running one, Archive only for one that is not running.
dashboard.easyenv.io/engineering/acme/labs[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/kebab-menu.webp)The menu of a running lab: Details, Invite Link, Clone and Save as template.
| Field | Type | What it does |
| --- | --- | --- |
| Details |  | The lab in a dialog: Overview, Monitoring, Members and Info. |
| Edit |  | The Edit Lab page. Not Started labs only. |
| Invite Link |  | A link or an email invitation into the lab. Running labs only. |
| Clone |  | A new lab with the same machines, started straight away if you tick it. |
| Save as template |  | The machines as a template for your account. |
| Archive |  | Off the list, into the Archived tab. Labs that are not running only. |

## Archive a lab

Click **Archive** in the menu of a lab that is not running. It moves to the Archived tab at once, with its audit and members kept.

## Bulk Archive

**Bulk Archive**, next to New Lab, archives many labs at once. Tick the labs in the dialog, or tick **Archive All Workspaces** for every terminated and not started lab in the account, then confirm. Running labs are left alone.
dashboard.easyenv.io/engineering/acme/labs[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/bulk-archive.webp)Bulk Archive. Running and starting labs are never archived.

## The Archived tab

The **Archived** tab of the Labs page lists every archived lab. Click **Unarchive** on a card to put it back in the list.
dashboard.easyenv.io/engineering/acme/labs/archived[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/archived-tab.webp)Archived labs keep everything; Unarchive moves one back.

## From the CLI
```sh
# Stop a running lab
easyenv workspace stop <lab-uuid>

# Give a running lab more time (30m, 2h, 1d)
easyenv workspace extend <lab-uuid> --duration 2h

# Start a lab that has not started yet
easyenv workspace start <lab-uuid>
```
