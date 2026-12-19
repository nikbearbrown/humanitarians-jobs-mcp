# Jobs MCP beta plugin

The plugin packages a read-only Jobs MCP connection and a shared onboarding and discovery skill. For the wider personal job-search toolkit, see [AI Jobs](https://github.com/nikbearbrown/ai-jobs). It is not a live job board and contains no upload, scheduling, or application tools. The skill directs the assistant to send only public search criteria to Jobs MCP. Your model provider has separate data-handling settings.

## Get the beta checkout

```sh
git clone --branch review/jobs-mcp-plugin-beta https://github.com/nikbearbrown/humanitarians-jobs-mcp.git
cd humanitarians-jobs-mcp
```

## Claude Code

Run from a checkout of this repository using `claude --plugin-dir ./plugins/jobs-mcp` for one session. For an install from the local checkout:

```sh
claude plugin marketplace add "$PWD"
claude plugin install jobs-mcp@humanitarians-jobs
```

Start a new session. Invoke `/jobs-mcp:jobs-pilot`.

## Codex

Run from a checkout of this repository:

```sh
codex plugin marketplace add "$PWD"
codex plugin add jobs-mcp@humanitarians-jobs
```

If your Codex CLI does not offer `plugin add`, open the ChatGPT desktop app, find **Jobs MCP** in the local **Humanitarians AI Jobs** plugin source, install it, and start a new Codex session. Ask Codex to use the `jobs-pilot` skill.

## First smoke test

Ask: “Use Jobs MCP. Show me what the current snapshot covers, then find three Boston-area organizations worth checking for robotics. Give a source and distinguish recruiting routes from verified open postings.”

The plugin already connects to the public MCP endpoint. If you previously installed the same endpoint manually, use one connection for testing to avoid seeing duplicate tools. No Jobs MCP API token is required; access to your agent client is separate. If you prefer not to install a plugin, connect the MCP manually and use the [AI Jobs companion skill](https://github.com/nikbearbrown/ai-jobs/blob/main/skills/personal-job-search/SKILL.md):

```sh
claude mcp add --transport http humanitarians-jobs https://jobs-mcp-pilot.humanitarians-jobs-worker.workers.dev/mcp
codex mcp add humanitarians-jobs --url https://jobs-mcp-pilot.humanitarians-jobs-worker.workers.dev/mcp
```

Use only the command for your client.
