## The Three Claude Products

|Product|What it is|Config lives|
|---|---|---|
|**Claude.ai / Chat**|Web/mobile/desktop chat|Anthropic cloud (account-based)|
|**Claude Code (CLI)**|Terminal agent|`~/.claude/`|
|**Claude Desktop**|Desktop app with Chat + Code + Cowork tabs|`~/Library/Application Support/Claude/`|

Claude Desktop's **Code tab** and the **Claude Code CLI** run the **same underlying engine** and share `~/.claude/`. The **Cowork tab** also runs on the Claude Code engine but in a sandboxed VM.

---

## Config File Locations (Mac)

### Claude Code CLI / Desktop Code Tab (shared)

```
~/.claude/
├── settings.json          # Global user settings, permissions, env vars
├── settings.local.json    # Machine-specific overrides (not synced)
├── CLAUDE.md              # Global instructions injected into every session
├── skills/                # ← Skills the Code tab reads
│   └── my-skill/
│       └── SKILL.md
├── commands/              # Custom slash commands
└── projects/              # Local session history

~/.claude.json             # Legacy global config; MCP servers, project configs
                           # (at home root, NOT inside ~/.claude/)

# Project-level (inside your repo):
.claude/
├── settings.json          # Team-shared settings (commit this)
├── settings.local.json    # Personal project overrides (gitignore this)
├── CLAUDE.md              # Project-specific instructions
├── skills/                # Project-scoped skills
└── .mcp.json              # Project-scoped MCP servers (commit for team)
```

### Claude Desktop App (UI-installed things)

```
~/Library/Application Support/Claude/
├── claude_desktop_config.json   # MCP servers for Claude Desktop Chat tab
├── local-agent-mode-sessions/
│   └── skills-plugin/           # ← Skills installed via Desktop UI
│                                #   (NOT read by Code tab — see bug below)
└── Claude Extensions Settings/  # DXT extension credentials (encrypted)
```

### Claude.ai / Chat (web)

- Skills stored **in your Anthropic account** (cloud, server-side)
- No local filesystem component

---

## Settings Precedence (Claude Code)

Higher overrides lower:

```
Managed (enterprise, can't override)
  └── Command line flags (session only)
        └── Local (.claude/settings.local.json)
              └── Project (.claude/settings.json)
                    └── User (~/.claude/settings.json)  ← lowest
```

---

## Skills — Where They Live & What Can Read Them

|Installed via|Stored at|Readable by|
|---|---|---|
|Claude.ai chat (web)|Anthropic cloud|Claude.ai only|
|Claude Code CLI|`~/.claude/skills/`|✅ CLI + ✅ Code tab|
|Desktop app UI|`~/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/`|⚠️ Desktop Chat/Cowork only — **NOT Code tab (bug)**|
|Project `.claude/skills/`|Repo directory|✅ CLI + ✅ Code tab (project-scoped)|

**Key rule:** The Code tab only reads `~/.claude/skills/`. Anything installed through the Desktop GUI goes to a different directory.

### Workaround (Desktop UI → Code tab)

If you install a skill via the Desktop UI and want it in the Code tab, symlink it:

```bash
ln -s ~/Library/Application\ Support/Claude/local-agent-mode-sessions/skills-plugin/ ~/.claude/skills/
```

---

## MCP Servers — Where They Live & What Can Read Them

|Configured via|Stored at|Readable by|
|---|---|---|
|Claude Desktop chat UI|`~/Library/Application Support/Claude/claude_desktop_config.json`|Desktop Chat tab only|
|Claude Code CLI (`claude mcp add`)|`~/.claude.json` (user-scoped)|✅ CLI + ✅ Code tab|
|Project `.mcp.json`|Repo directory|✅ CLI + ✅ Code tab (project-scoped)|
|Desktop DXT Extensions (GUI)|`~/Library/Application Support/Claude/Claude Extensions Settings/`|⚠️ NOT Code tab (same bug as skills)|

**MCP servers are not shared between Claude Desktop chat and Claude Code.** Each needs its own separate config.

---

## CLAUDE.md — How It Works

- Loaded at session start and **stays in context for the entire session**
- Counts against your token budget immediately (shows as "memory files" in `/context`)
- Survives context compaction — conversation history gets summarized but CLAUDE.md persists
- Multiple files are concatenated in order of specificity

### CLAUDE.md Hierarchy (all loaded together)

```
~/.claude/CLAUDE.md              # Global — applies to all projects
<repo>/../CLAUDE.md              # Parent directories (walks up)
<repo>/CLAUDE.md                 # Project root
<repo>/src/CLAUDE.md             # Subdirectory (loaded when working in that dir)
```

**CLAUDE.md is Claude Code only.** Claude.ai chat and Claude Desktop chat have no equivalent (Desktop Cowork uses "Global instructions" and "Folder instructions" in Settings instead).

---

## Plugins (Claude Code specific)

Configured in `settings.json` via `enabledPlugins`:

```json
{
  "enabledPlugins": {
    "formatter@team-tools": true,
    "experimental@personal": false
  }
}
```

Scoped like all other settings (user → project → local). No equivalent in Claude.ai chat.

---

## Cross-Product Availability Summary

|Feature|Claude.ai Chat|Desktop Chat tab|Desktop Code tab|Desktop Cowork tab|Claude Code CLI|
|---|---|---|---|---|---|
|Skills (built-in)|✅ Paid plans|✅|✅|✅|✅|
|Skills (custom, uploaded)|✅ Paid plans|?|✅ (`~/.claude/skills/`)|?|✅|
|Skills (Desktop UI installed)|❌|✅|⚠️ Bug|✅|❌|
|CLAUDE.md|❌|❌|✅|❌|✅|
|MCP Servers|Via Connectors UI|Via `claude_desktop_config.json`|Via `~/.claude.json`|Via Connectors|Via `~/.claude.json`|
|Plugins|❌|❌|✅|✅|✅|
|Session history shared|—|No|No|No|No (separate)|
|Config shared w/ CLI|—|No|✅ Yes|No|—|

---

## Active Known Bug (as of March 2026)

**Skills and DXT Extensions installed via Desktop UI are not available in the Code tab.**

- Skills: Desktop stores in `.../local-agent-mode-sessions/skills-plugin/` but Code tab reads `~/.claude/skills/`
- Extensions: Desktop stores credentials in `.../Claude Extensions Settings/` but Code tab only reads `~/.claude/mcp_settings.json`
- Filed: [anthropics/claude-code #28775](https://github.com/anthropics/claude-code/issues/28775)
- Status: Open bug, not yet fixed

---

## Official Docs

- Claude Code settings & skills: https://code.claude.com/docs/en/settings
- Claude Code desktop: https://code.claude.com/docs/en/desktop
- Anthropic skills repo: https://github.com/anthropics/skills
- Cowork: https://support.claude.com/en/articles/13345190-get-started-with-cowork
- MCP protocol: https://modelcontextprotocol.io

---

*Return to the [Course Index](0.0-course-index.md).*