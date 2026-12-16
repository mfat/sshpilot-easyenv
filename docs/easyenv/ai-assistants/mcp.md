<!-- Source: https://easyenv.io/docs/ai-assistants/mcp -->
<!-- Saved: 2026-12-17 -->

# Connect an AI assistant (MCP)

Use EasyEnv from Claude, ChatGPT, Gemini, Cursor or any app that speaks MCP: build a test, invite candidates, start a lab, all in plain words. You sign in with your EasyEnv login; there is no token to copy.

## What it is
EasyEnv has an MCP server, so the AI assistant you already use can work in EasyEnv for you. Ask it in plain words, for example *"Create a senior DevOps interview with five Kubernetes questions and invite [[email protected]](https://easyenv.io/cdn-cgi/l/email-protection)"*, and it calls EasyEnv to do it. It acts as you, in the accounts you are a member of, and nowhere else.

Every app needs the same one thing, the server URL:
```
https://mcp.easyenv.io/mcp
```

You sign in with your EasyEnv login the first time an app connects, and press **Allow**. There is no token or client secret to copy. EasyEnv is not listed in the apps' own directories yet, so you add it by this URL.

## Find the page
Open the profile menu (your name at the bottom of the sidebar) and click **AI assistants**. The page has the URL with a copy button, the steps for each app, an example of a conversation, and the apps you have already connected.
dashboard.easyenv.io/connect/mcp[ (opens the full-size picture)](https://easyenv.io/static/docs/account/mcp.webp)AI assistants. Pick your app under Connect and follow its steps.

## Claude
### Claude app, web or desktop
1. In Claude, open **Settings → Connectors**.
2. Click **Add custom connector**, name it `EasyEnv` and paste the URL.
3. Press **Connect**, sign in to EasyEnv and press **Allow**.
4. In a chat, switch EasyEnv on from the **+** menu.

### Claude Code
```sh
claude mcp add --scope user --transport http easyenv https://mcp.easyenv.io/mcp
```

Then, inside Claude Code, run `/mcp`, pick easyenv and sign in. `--scope user` makes it available in every project, not only the folder you ran the command in.

## ChatGPT
### ChatGPT app, web or desktop
1. In ChatGPT, open **Settings → Apps & Connectors → Advanced settings** and turn on **Developer mode**.
2. Back in **Apps & Connectors**, click **Create**: name `EasyEnv`, the URL, authentication **OAuth**.
3. Sign in to EasyEnv and press **Allow**.
4. In a chat, pick EasyEnv from the **+** menu.

Developer mode needs a paid ChatGPT plan.

### Codex CLI
```sh
codex mcp add easyenv --url https://mcp.easyenv.io/mcp
```

It opens the EasyEnv sign-in in your browser. If it does not, run `codex mcp login easyenv`.
dashboard.easyenv.io/connect/mcp[ (opens the full-size picture)](https://easyenv.io/static/docs/account/mcp-chatgpt.webp)Each app's tab has its app steps and its command-line tool.

## Gemini
### Gemini app, web
1. On gemini.google.com, open **Settings → Connected Apps**.
2. Under **Custom apps**, click **Add a custom app**, paste the URL and click **Next**.
3. Sign in to EasyEnv and press **Allow**.
4. In a chat, type `@` and pick EasyEnv.

Custom apps in Gemini are for personal Google accounts in the US, for now.

### Gemini CLI
```sh
gemini mcp add --scope user --transport http easyenv https://mcp.easyenv.io/mcp
```

Then, inside Gemini CLI, run `/mcp auth easyenv` to sign in.

## Cursor, VS Code and others
### Cursor
Add this to `~/.cursor/mcp.json`, then press **Connect** next to easyenv in **Settings → MCP**:
```json
{
  "mcpServers": {
    "easyenv": {
      "url": "https://mcp.easyenv.io/mcp"
    }
  }
}
```

### VS Code
```sh
code --add-mcp '{"name":"easyenv","type":"http","url":"https://mcp.easyenv.io/mcp"}'
```

VS Code asks you to sign in the first time Copilot uses EasyEnv.

### Anything else
Any app that supports remote MCP servers: add a server with the URL. It signs in with your EasyEnv login and registers itself, so there is no client id or secret to fill in.

## What it can do
- Interviews and questions
- Invite candidates
- Start, stop and extend labs
- Courses and challenges
- Your plan, credits and usage

It cannot sit a live interview.

## Connected apps and interview results
The apps you have connected are listed at the bottom of the page, under **Connected AI apps**, and on your profile. **Disconnect** takes an app's access away.

Prefer a terminal? The [EasyEnv CLI](https://easyenv.io/docs/cli/install) does the lab and machine side from your own shell.
