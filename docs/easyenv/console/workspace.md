<!-- Source: https://easyenv.io/docs/console/workspace -->
<!-- Saved: 2026-12-17 -->

# Lab console

Everything you do in a running lab: the terminal, more boxes, ports and the port view, the editor and its git history, stacks, the AI side panel, chat, and leaving or ending the lab.

## Open the console

In **Labs**, click **Console** on a running lab. The address is `/console/<account>/workspace/<lab-id>`; bookmark it to come straight back. Only one browser tab per person can hold a console: opening it in a second tab takes it over from the first.

## Work in the terminal

The terminal is a real shell on the selected box, signed in as the box's user with `sudo`. Pipes, background jobs, full screen programs (vim, htop, k9s) and copy and paste all work. The toolbar above it has:

- **Search**: find text in the scrollback.
- **Clear terminal**.
- **Common commands**: commands the box's recipe suggests, ready to run.
- **Reconnect**: opens the shell again if the connection dropped.
- **View Credentials**: the box's address and login, for SSH from your own machine.

## Add a box

Click **Add box** at the bottom of the left rail. A list of recipes opens under it; type in **Search recipes…** to filter it and click the recipe you want. Confirm in **Add Box to Running Workspace**: the box is created and provisioned straight away, joins the lab's private network, and appears in the rail. Add stacks to it afterwards with the stacks dialog.
dashboard.easyenv.io/console/acme/workspace/api-dev[ (opens the full-size picture)](https://easyenv.io/static/docs/console/add-box.webp)Add box lists the recipes you can add to the running lab.

## Port view

The port view shows a web page served by the box (a dev server, a dashboard, a desktop) inside the console. The port view menu in the pane toolbar lists what the box serves:

- **Terminal** and **Editor**: back to the box's terminal or the editor.
- The ports the box's recipe and stacks declare, each with its port number.
- **Custom port**: any other port, for instance the dev server you just started.
dashboard.easyenv.io/console/acme/workspace/api-dev[ (opens the full-size picture)](https://easyenv.io/static/docs/console/port-view-menu.webp)The port view menu of a plain Ubuntu box: no ports declared yet, so Editor, Terminal and Custom port. A port marked with a lock is visible only to you, not to the others in a shared session.

1. Start a web server on the box, for instance `python3 -m http.server 8080`.
2. Open the port view menu and click **Custom port**.
3. Type the port number (1 to 65535) and click **Open**.
dashboard.easyenv.io/console/acme/workspace/api-dev[ (opens the full-size picture)](https://easyenv.io/static/docs/console/custom-port.webp)Custom port: type the port and click Open. The page opens in the middle of the console, with Back, Forward, Refresh and Full Screen above it.

A box with a desktop (the **Desktop** stack, or the XFCE recipe) opens its desktop in the port view when it starts. The menu lists it under the desktop's name (XFCE, i3 or GNOME Flashback) on port 6910, with a lock: the other people in a shared session do not see it.

## Editor

Click the editor button (Ctrl+Alt+O) to open the box's files in a code editor. The file tree is on the left; type in **Open file by name…** to jump to a file. **Back to Terminal** (Ctrl+Alt+S) returns to the shell, and the editor can show a terminal under the file as well.
dashboard.easyenv.io/console/acme/workspace/api-dev[ (opens the full-size picture)](https://easyenv.io/static/docs/console/editor.webp)The editor with cart.py open. Lines changed since the last commit are marked in the gutter.

## Git history

When the open folder is in a git repository, the editor shows a git button; its tooltip names the repository. Click it to see the repository's history: the uncommitted changes first, then the commits, newest first. Click one to see what it changed. The history is read only, and it is yours alone: opening it does not move anyone else's editor.
dashboard.easyenv.io/console/acme/workspace/api-dev[ (opens the full-size picture)](https://easyenv.io/static/docs/console/editor-git.webp)Git history in the editor: the uncommitted change to cart.py, and the commit before it.

## Stacks

A stack is software you add to a box: a language, a database, a tool such as Claude Code or Git. Click **Stacks (install on this box)** in the pane toolbar. The dialog, **Apply stack to <box>**, has two tabs: **Catalog**, every stack you can add, with a search and filters (Languages, Tools, Docker, Scripts, desktop and more), and **Applied**, the stacks already on the box. Pick a stack, fill in its settings if it has any, and apply it; it installs on the running box. A greyed-out stack needs something the box does not have yet, such as a Kubernetes cluster for ArgoCD or Helm.
dashboard.easyenv.io/console/acme/workspace/api-dev[ (opens the full-size picture)](https://easyenv.io/static/docs/console/stacks.webp)The stacks dialog for the App box. Claude Code and VS Code (code-server) are stacks like any other.

## AI side panel

The AI tab knows the lab's boxes. Type in **Ask anything…** and press Enter. The picker next to the send button chooses the model and the mode:

- **Chat**: ask questions and talk it through. The AI does not touch the boxes.
- **Agent**: the AI does the work itself: it runs commands and edits files on the boxes.
- **Plan**: the AI reads the boxes and writes a step-by-step plan, without changing anything.

The models are the ones your account has enabled. A box with Claude Code or an open model is listed in the picker too. Answers spend the account's AI credits. **New chat** (the `+` in the panel header) starts a fresh conversation.
dashboard.easyenv.io/console/acme/workspace/api-dev[ (opens the full-size picture)](https://easyenv.io/static/docs/console/ai-panel.webp)The picker next to the send button: the mode above, the account's enabled models below.

## Chat with members

The **Chat** tab is a text channel for everyone in the console. A badge on the tab counts unread messages. Use it while someone else has control of the terminal.

## Leave or end

Click **End or leave workspace**, the last button in the top bar:

- **Leave workspace**: exit without stopping. The lab keeps running for the other members and for you to come back to.
- **End workspace**: stop all resources permanently.
dashboard.easyenv.io/console/acme/workspace/api-dev[ (opens the full-size picture)](https://easyenv.io/static/docs/console/leave-menu.webp)Leave keeps the lab running; End stops it.
