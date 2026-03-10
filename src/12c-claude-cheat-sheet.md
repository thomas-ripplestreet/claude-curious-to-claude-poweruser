# Claude Ecosystem Cheat Sheet

> Models · API · Config · Products · Prompting — Mar 2026

---

## Current Models (4.5 Family)

| Model      | API String                   | Best For                                             |
| ---------- | ---------------------------- | ---------------------------------------------------- |
| Opus 4.6   | `claude-opus-4-6`            | Most advanced. Complex reasoning, coding, research   |
| Opus 4.5   | `claude-opus-4-5-20251101`   | Multi-day dev projects, enterprise workflows, agents |
| Sonnet 4.5 | `claude-sonnet-4-5-20250929` | Best all-rounder. Daily coding, analysis, content    |
| Haiku 4.5  | `claude-haiku-4-5-20251001`  | Fast & cheap. High-volume, real-time, cost-sensitive |

Also available: Sonnet 4 (`claude-sonnet-4-20250514`), Opus 4.1.

**Retired:** Claude 3.5 Sonnet (Feb 2026), Claude 3.7 Sonnet (Oct 2025), Claude 3 Opus (Jul 2025).

---

## Products & Access

| Product | What It Is | Access Via |
|---------|-----------|------------|
| claude.ai | Web/mobile/desktop chat | Free / Pro / Max / Team / Enterprise |
| Claude API | REST API for apps | API key + pay-per-token |
| Claude Code | Agentic terminal coding tool | Pro/Max subscription or API key |
| Claude in Chrome | Browsing agent (beta) | claude.ai subscription |
| Claude in Excel | Spreadsheet agent (beta) | claude.ai subscription |
| Cowork | Desktop file/task automation | claude.ai subscription |

Cloud partners: Also available on AWS Bedrock, Google Vertex AI, and Microsoft Foundry with native IAM/billing.

---

## API Quick Reference

### Messages API — Minimal cURL Request

```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-sonnet-4-5-20250929",
    "max_tokens": 1024,
    "messages": [
      {"role": "user", "content": "Hello"}
    ]
  }'
```

### Python SDK

```python
# pip install anthropic
from anthropic import Anthropic

client = Anthropic()  # reads ANTHROPIC_API_KEY env var

msg = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=1024,
    system="You are a helpful assistant.",
    messages=[
        {"role": "user", "content": "Hello"}
    ]
)
print(msg.content[0].text)
```

### Required Headers

| Header | Value |
|--------|-------|
| `x-api-key` | Your API key (`sk-ant-...`) |
| `anthropic-version` | `2023-06-01` |
| `content-type` | `application/json` |

### Key Endpoints

| Endpoint | Purpose |
|----------|---------|
| `POST /v1/messages` | Send a message (core endpoint) |
| `POST /v1/messages/batches` | Batch processing |
| `POST /v1/messages/count_tokens` | Count tokens before sending |
| `GET /v1/models` | List available models |
| `POST /v1/files` | Upload files (beta) |

### Response Shape

```json
{
  "id": "msg_01XFD...",
  "type": "message",
  "role": "assistant",
  "content": [
    { "type": "text", "text": "Hello!" }
  ],
  "stop_reason": "end_turn",
  "usage": { "input_tokens": 12, "output_tokens": 6 }
}
```

---

## Tool Use / Function Calling

### Define a Tool

```json
{
  "name": "get_weather",
  "description": "Get weather for a city",
  "input_schema": {
    "type": "object",
    "properties": {
      "location": {
        "type": "string",
        "description": "City name"
      }
    },
    "required": ["location"]
  }
}
```

### The Loop

1. You send `messages` + `tools` array
2. Claude responds with `stop_reason: "tool_use"` + a `tool_use` content block
3. You execute the tool, then send back a `tool_result` block (in a `role: "user"` message)
4. Claude generates its final text response using the result

### Built-In API Tools

| Tool | How to Enable |
|------|--------------|
| Web search | `type: "web_search_20250305"` in tools array |
| Code execution | Sandboxed Python execution (beta) |
| Computer use | Control desktop environments (beta) |
| Bash / text editor | Terminal & file editing |
| MCP connector | Connect to remote MCP servers (beta) |

---

## Claude Code Config Files

### Settings Hierarchy (highest → lowest priority)

| File | Scope | Shared? |
|------|-------|---------|
| Managed settings | Enterprise (remote/MDM) | Org-wide |
| `~/.claude/settings.json` | User — all projects | Personal |
| `.claude/settings.json` | Project — checked into git | Team |
| `.claude/settings.local.json` | Project — git-ignored | Personal |

### Memory Files (CLAUDE.md)

- `CLAUDE.md` in project root → project-wide context & instructions
- `~/.claude/CLAUDE.md` → global instructions for all projects
- Loaded automatically at session start

### MCP Server Config Locations

- `.mcp.json` — project root (version-controlled)
- `.claude/settings.local.json` — project-specific, not committed
- `~/.claude/settings.local.json` — user-level local MCP

### Legacy Config

- `~/.claude.json` — preferences, OAuth, MCP, project state (legacy grab bag)

---

## Claude Code CLI

### Launch Modes

```bash
# Interactive REPL
claude

# With initial prompt
claude "explain this codebase"

# Print mode (query once, exit)
claude -p "what does main.py do?"

# Pipe content in
cat error.log | claude -p "explain this error"

# Pick a model
claude --model claude-opus-4-6
```

### Slash Commands (in-session)

| Command | Purpose |
|---------|---------|
| `/help` | Show all commands |
| `/model` | Switch model mid-session |
| `/permissions` | Edit allow/ask/deny rules |
| `/status` | Show active settings & sources |
| `/bug` | Report a bug to Anthropic |
| `/clear` | Clear conversation context |

### In-Session Shortcuts

- `@filename` — reference a file in your prompt
- `!command` — run shell command directly (bypasses Claude)
- Custom commands: `.claude/commands/` or `~/.claude/commands/`

---

## Claude Code Permissions

### settings.json Format

```json
{
  "permissions": {
    "allow": [
      "Bash(git commit:*)",
      "Bash(npm test)",
      "Read",
      "Write"
    ],
    "deny": [
      "Bash(rm -rf:*)"
    ]
  }
}
```

### Permission Levels

- **allow** — runs automatically, no confirmation
- **ask** — (default) prompts you to approve
- **deny** — blocked entirely

### Built-In Tools

`Bash` — run shell commands · `Read` — read files · `Write` — write/create files · `Edit` — edit existing files · `WebFetch` — fetch URLs

---

## Key Environment Variables

| Variable | Purpose |
|----------|---------|
| `ANTHROPIC_API_KEY` | API auth (`sk-ant-...`) |
| `ANTHROPIC_MODEL` | Default model for Claude Code |
| `ANTHROPIC_BASE_URL` | Custom API endpoint |
| `CLAUDE_CODE_MAX_OUTPUT_TOKENS` | Limit output tokens |
| `BASH_DEFAULT_TIMEOUT_MS` | Shell command timeout |
| `CLAUDE_CODE_DISABLE_ANALYTICS` | Disable telemetry |

Set in `~/.bashrc`, `~/.zshrc`, or in `~/.claude/settings.json` under the `"env"` key.

---

## Prompting Patterns

### System Prompt (API)

```python
msg = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=1024,
    system="You are a senior code reviewer. Be concise. Flag security issues.",
    messages=[...]
)
```

### Key Techniques

- **XML tags** — structure inputs: `<context>`, `<instructions>`, `<examples>`
- **Few-shot examples** — show input/output pairs
- **Chain of thought** — "Think step by step" or use extended thinking
- **Prefill** — start assistant response to constrain format
- **Role assignment** — "You are a ___" in system prompt
- **Negative examples** — show what NOT to do

### Prefill Technique

```python
messages=[
    {"role": "user", "content": "List 3 colors as JSON"},
    {"role": "assistant", "content": "["}
]
# Claude continues from "[" → valid JSON array
```

### Extended Thinking (API)

```python
msg = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=16000,
    thinking={
        "type": "enabled",
        "budget_tokens": 10000
    },
    messages=[...]
)
# Response includes thinking blocks + text blocks
```

### Structured Output (Beta)

Beta header: `structured-outputs-2025-11-13`. Forces JSON schema conformance. Available for Sonnet 4.5 & Opus 4.1+.

---

## Features by Product

| Feature | claude.ai | API | Claude Code |
|---------|-----------|-----|-------------|
| Web search | ✓ | ✓ (tool) | ✓ (WebFetch) |
| File uploads | ✓ | ✓ (Files API beta) | ✓ (reads filesystem) |
| Vision (images) | ✓ | ✓ | ✓ |
| Tool use / functions | built-in (connectors) | ✓ | built-in + MCP |
| Extended thinking | ✓ | ✓ | ✓ (default on) |
| Code execution | ✓ (artifacts) | ✓ (tool, beta) | ✓ (bash, native) |
| MCP servers | ✓ (connectors) | ✓ (mcp-client beta) | ✓ (first-class) |
| Memory | ✓ (opt-in) | ✓ (tool) | CLAUDE.md files |
| Prompt caching | — | ✓ | — |
| Batch API | — | ✓ | — |
| Computer use | — | ✓ (tool) | — |
| Agent Skills | ✓ | ✓ (beta) | ✓ (SKILL.md) |

---

## Beta Feature Headers

Pass these in the `anthropic-beta` header (comma-separated).

| Beta Header | Feature |
|-------------|---------|
| `computer-use-2025-01-24` | Computer use |
| `interleaved-thinking-2025-05-14` | Think between tool calls |
| `code-execution-2025-05-22` | Sandboxed Python exec |
| `mcp-client-2025-11-20` | MCP server connector |
| `structured-outputs-2025-11-13` | Guaranteed JSON schema |
| `files-api-2025-04-14` | File uploads |
| `skills-2025-10-02` | Agent Skills |
| `context-1m-2025-08-07` | 1M token context window |
| `prompt-caching-2024-07-31` | Prompt caching |

---

## Model Context Protocol (MCP)

An open protocol for connecting AI to external tools and data sources. Servers expose tools; clients (Claude) call them.

### Add MCP Server (Claude Code CLI)

```bash
claude mcp add my-server -- npx my-mcp-server
```

### Or add to .mcp.json

```json
{
  "mcpServers": {
    "my-server": {
      "command": "npx",
      "args": ["my-mcp-server"]
    }
  }
}
```

### API MCP Connector (Beta)

```json
"mcp_servers": [{
  "type": "url",
  "url": "https://mcp.example.com/sse",
  "name": "my-mcp"
}]
```

---

## Common Gotchas & Tips

- **System prompt is NOT a message** — it's a top-level `system` param, not in the `messages` array (unlike OpenAI)
- **Messages must alternate roles** — user/assistant/user/assistant. Can't have two user messages in a row.
- **`max_tokens` is required** — Claude won't infer a default; you must set it
- **Content is an array** — `response.content` is a list of blocks (text, tool_use, etc.), not a single string
- **Tool results go in user messages** — after a tool_use, you send `role: "user"` with a `tool_result` block, including the full conversation history
- **Prompt caching** — use `cache_control: {"type": "ephemeral"}` on system prompts / large content blocks to save cost on repeat calls
- **Claude Code `settings.json` ≠ `~/.claude.json`** — the legacy file still works for some things; the new hierarchy is `~/.claude/settings.json`
- **Claude Code model switch** — use `/model` in-session or `ANTHROPIC_MODEL` env var
- **Extended thinking charges tokens** — thinking tokens count toward billing; set a `budget_tokens` limit
- **Stop reasons matter** — `end_turn` = done, `tool_use` = needs tool result, `max_tokens` = truncated (increase max_tokens)
- **Vision is built-in** — just include `type: "image"` content blocks; no separate endpoint needed
- **No localStorage in artifacts** — if building on claude.ai, use React state or in-memory storage; browser storage APIs are blocked

---

## Quick Links

| Resource         | URL                                   |
| ---------------- | ------------------------------------- |
| API Docs         | docs.claude.com / platform.claude.com |
| Claude Code Docs | code.claude.com/docs                  |
| Help Center      | support.claude.com                    |
| API Console      | console.anthropic.com                 |
| Status           | status.anthropic.com                  |
| Product News     | anthropic.com/news                    |
| Discord          | Claude Developers Discord             |
| Prompt Guide     | docs.claude.com → prompt engineering  |

---

*Return to the [Course Index](0.0-course-index.md).*
