<!-- Source: https://easyenv.io/docs/reference/glossary -->
<!-- Saved: 2026-12-17 -->

# Glossary

A flat dictionary of every term we use across the dashboard, the CLI, and the API.

## Core terms

| Field | Type | What it does |
| --- | --- | --- |
| Account |  | A person or an organization. Holds the members, the plan, the files and everything made in it. |
| Lab |  | A set of machines that start, run and stop together, with a console in the browser. The CLI and API call it a workspace. |
| Machine (box) |  | One Linux virtual machine in a lab. |
| Recipe |  | The blueprint that builds one machine from scratch (one Ansible role). |
| Stack |  | A service or tool installed onto a machine on top of its recipe, such as Docker, a database or a desktop. Added when you build a lab or later from the console. |
| Template |  | A saved lab shape: which recipes and stacks, on which machine sizes. Start a new lab from it. |
| Port view |  | The console menu that opens a port of a machine: a web app, an editor, a desktop. |
| TTL |  | Time-to-live. When it runs out, the lab stops on its own. |

## Products

| Field | Type | What it does |
| --- | --- | --- |
| Engineering Lab |  | Labs for your own work: build, test, demo and share real machines. |
| System Design Lab |  | A canvas for drawing a system (services, queues, databases) that you can simulate and share. Under Labs, on the System Design tab. |
| Engineering Courses |  | Hands-on courses: each lesson can start a machine, with an AI tutor that knows the lesson. |
| Engineering Challenge |  | A timed task on a real machine, graded out of 100: find the bug, fix the service, ship the feature. |
| Interview |  | The hiring product: Tests, candidates and their results. Interview (Company) for the hiring team, Interview (Candidate) for the person being interviewed. |

## People and access

| Field | Type | What it does |
| --- | --- | --- |
| Profile |  | A single user, email-verified. |
| Account member |  | A profile in an account, with a role: Owner, Admin or Collaborator. |
| Admin / Collaborator / Viewer |  | The three roles on one lab. Admin: full control, members included. Collaborator: edits and runs the machines. Viewer: read-only, watches the session live. |
| Invite Link |  | A link to a running lab that lets someone join it as a Collaborator or Viewer. It either expires after the first person joins or stays until you delete it. |
| Service token |  | A long-lived personal token used by the CLI, the API and CI. |

## Hiring terms

| Field | Type | What it does |
| --- | --- | --- |
| Test |  | A reusable assessment: the questions and the machine they run on. One Test, many candidate interviews. |
| Interview |  | One sitting of a Test by one candidate. Live or take-home assignment. |
| Live interview |  | Synchronous: you and the candidate share the machine in real time, with a video call. |
| Take-home assignment |  | Async. The candidate works on their own schedule inside a date range, and you review the replay. |
| Question |  | One unit inside a Test: a hands-on challenge, a system design, a whiteboard, or a choice, true-false or text question. |
| Challenge question |  | A hands-on question: a machine with something intentionally broken that the candidate must fix. |
| Pass condition |  | The check that decides whether a hands-on challenge was solved. Run on submission. |
| Replay |  | The recording of an interview, with a scrub timeline. |
