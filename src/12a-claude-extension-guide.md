> A comprehensive reference covering every mechanism for customising Claude's behaviour — what each does, when to use it, strengths, weaknesses, and how they stack together. Last verified: March 2026

---

## The Mental Model

Think of Claude's customisation layers like an onion. From outermost (broadest) to innermost (most specific):

```
Memory / Custom Instructions   ← who you are, always on
  └── Projects                 ← what you're working on
        └── Skills             ← how to do specific tasks
              └── MCP Servers  ← what external tools to use
                    └── CLAUDE.md       ← (Code) project rules
                          └── Hooks     ← (Code) deterministic automation
                                └── Plugins ← (Cowork) bundled packages
```

Each layer answers a different question. Knowing which layer to reach for is the superpower.

---

## 1. Custom Instructions (User Preferences)

**What it is:** A persistent, always-on system-level instruction set about you and how you like to work. Set once in Settings, applied to every conversation.

**Where:** Claude.ai → Settings → User preferences (also available in Claude Desktop chat)

**Strengths:**

- Zero effort per conversation — set it and forget it
- Applies universally across all chats and projects
- Great for personality/tone preferences, communication style, output format defaults

**Weaknesses:**

- Token budget is limited — can't fit much detail
- Blunt instrument: applies to everything, even when irrelevant
- No conditional logic ("only do this when X")
- Gets ignored if overloaded with too much content

**When to use:**

- "Always respond concisely"
- "I'm a senior backend engineer, assume technical knowledge"
- "Ask clarifying questions before starting complex tasks"
- "I'm based in London, use British English and £ for currency"

**When NOT to use:**

- Detailed domain-specific procedures → use a Skill
- Context about a specific project → use a Project
- Anything longer than a paragraph or two

---

## 2. Memory (claude.ai)

**What it is:** Claude learns and stores facts about you across conversations. Automatically updates as you chat. You can view, edit, and delete what it remembers.

**Where:** Claude.ai → Settings → Memory. Stored in your Anthropic account (cloud). Separate memory per Project.

**Available on:** Pro, Max, Team, Enterprise (Team/Enterprise enabled by org admins)

**Strengths:**

- Truly passive — Claude builds context without you doing anything
- Project-scoped memory prevents bleed between unrelated work
- Fully editable: you control what's remembered
- Incognito mode available when you don't want anything saved

**Weaknesses:**

- Claude decides what to remember — may miss things you care about
- Cloud-stored, so subject to Anthropic's data policies
- Not available in Claude Code or Cowork
- Can accumulate stale/wrong memories over time if not pruned

**When to use:**

- You want Claude to remember your role, preferences, and ongoing context without maintaining them yourself
- Long-term projects where context builds up over weeks/months

**When NOT to use:**

- Sensitive information you don't want stored in the cloud
- Claude Code / Cowork workflows (use CLAUDE.md instead)
- When you need consistent, exact instructions (Memory is fuzzy by nature)

---

## 3. Projects + Knowledge Base

**What it is:** Self-contained workspaces with their own chat history, uploaded documents, and custom instructions. Everything in a project's knowledge base is available across all chats within it.

**Where:** Claude.ai sidebar → Projects. Available in Claude Desktop chat tab too.

**Available on:** Pro, Max, Team, Enterprise (Team/Enterprise can share projects org-wide)

**Strengths:**

- Upload documents, code, reference material once — Claude uses them forever within the project
- RAG mode auto-activates on paid plans when content exceeds context limits (up to 10x capacity expansion)
- Per-project instructions let you tailor tone, role, approach
- Team/Enterprise: shareable across the org with view/edit permissions
- Chat history is preserved within the project

**Weaknesses:**

- Context is NOT shared across chats within a project (only the knowledge base is shared)
- Knowledge base is static — Claude doesn't update it automatically
- Not available in Claude Code CLI or Cowork
- RAG retrieval is imperfect — very specific or obscure content may not surface reliably

**When to use:**

- A product launch with accumulating research and specs
- An ongoing client engagement where Claude needs background
- A codebase reference project for your team
- Anywhere context accumulates over time

**When NOT to use:**

- Procedures and workflows → use a Skill
- Universal preferences → use Custom Instructions
- Agentic/coding work → use CLAUDE.md

**Pro tip:** Projects give Claude the _what_ (background knowledge). Skills give Claude the _how_ (procedures). Use them together.

---

## 4. Skills

**What it is:** Modular SKILL.md files that teach Claude specialised procedures, workflows, or domain knowledge. Claude auto-detects which skill is relevant and loads it on demand — only paying the token cost when actually needed.

**Where:**

- **Claude.ai:** Settings → Capabilities → Skills (toggle on built-ins, upload custom)
- **Claude Code CLI:** `~/.claude/skills/` (global) or `.claude/skills/` (project)
- **Desktop Code tab:** Same as CLI (`~/.claude/skills/`)
- **Cowork:** Via the Customize panel (stored separately — see storage reference doc)

**Available on:** Pro, Max, Team, Enterprise

**Format:**

```
my-skill/
├── SKILL.md        # Required: frontmatter + instructions
├── templates/      # Optional: templates for Claude to fill
├── examples/       # Optional: example outputs
└── scripts/        # Optional: executable code Claude can run
```

**Strengths:**

- Progressive disclosure: only loads when relevant — doesn't bloat every conversation
- Can bundle executable scripts for deterministic tasks (PDF manipulation, Excel operations, etc.)
- Portable: same SKILL.md format works across claude.ai, Claude Code, and the API
- Can encode institutional knowledge once and reuse it everywhere
- Multiple skills compose automatically — Claude identifies which ones apply

**Weaknesses:**

- Description quality determines trigger reliability — a vague description means the skill won't activate when you need it
- If you have many skills, they can hit a character budget limit (2% of context window)
- claude.ai doesn't support org-wide custom skill distribution (only Team/Enterprise admins can provision)
- Skills installed via Desktop GUI don't automatically appear in the Code tab (known bug)
- Requires code execution to be enabled in claude.ai

**When to use:**

- Repeatable procedures: "always review code using OWASP standards"
- Domain expertise: brand guidelines, writing style, analysis frameworks
- Complex multi-step workflows that would need re-explaining every time
- When you find yourself copying the same instructions across multiple Projects

**When NOT to use:**

- Accumulated project context → use a Project
- Universal tone/style prefs → use Custom Instructions
- Connecting to external services → use MCP

**The description is everything.** Claude decides whether to invoke a skill based entirely on its name and description. If a skill isn't triggering, rewrite the description to be more specific about triggers and use cases.

---

## 5. MCP Servers (Model Context Protocol)

**What it is:** A standard protocol for connecting Claude to external tools, data sources, and services. Think of it as plugins that give Claude live access to the outside world — databases, APIs, file systems, SaaS tools.

**Where:**

- **Claude Desktop chat:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Claude Code CLI / Desktop Code tab:** `~/.claude.json` (user) or `.mcp.json` (project)
- **Claude.ai:** Via "Connectors" in the UI (remote/managed MCPs only)

**Common MCPs:** GitHub, Slack, Notion, Linear, Google Drive, Postgres, filesystem, web fetch, browser control

**Strengths:**

- Gives Claude real-time access to live data (not just static uploads)
- Claude can take actions: create issues, send messages, query databases, read/write files
- Project-scoped `.mcp.json` can be committed to git and shared with your team
- Remote MCPs (via Connectors UI) require no local setup

**Weaknesses:**

- Local MCP setup requires terminal/JSON config editing — not beginner friendly
- MCPs are not shared between Claude Desktop chat and Claude Code — each needs its own config
- Desktop GUI-installed extensions don't work in the Code tab (known bug — see storage reference)
- Security risk surface: MCPs can take real actions, so trust matters
- No cross-device sync for locally configured MCPs

**When to use:**

- You want Claude to query live data (your database, an API, your calendar)
- You want Claude to take actions in external systems (create a GitHub issue, send a Slack message)
- Your team needs the same integrations — use `.mcp.json` in the repo

**When NOT to use:**

- Static reference material → upload to a Project knowledge base
- Reusable procedures → use a Skill
- You just want Claude to know about a tool, not connect to it

---

## 6. CLAUDE.md (Claude Code only)

**What it is:** Markdown files that inject persistent instructions into every Claude Code session. Loaded at session start, survive context compaction, and stay in context for the entire session.

**Where (hierarchy — all loaded together):**

```
~/.claude/CLAUDE.md              # Global: all projects
<repo>/CLAUDE.md                 # Project root
<repo>/subdir/CLAUDE.md          # Loaded when working in that subdirectory
```

**Strengths:**

- Survives context compaction — conversation gets summarised but CLAUDE.md persists
- Hierarchical: global rules + project overrides + directory-specific rules
- The single best place for project-specific rules that must always apply
- Can reference other files: "See ARCHITECTURE.md for system design"
- Supports a "Compact Instructions" section to control what's preserved during compaction

**Weaknesses:**

- Costs tokens every session regardless of relevance — it's always loaded
- Claude Code only — no equivalent in claude.ai chat
- Bloated CLAUDE.md causes Claude to ignore instructions (it gets lost in the noise)
- One big CLAUDE.md per project root — can become a dumping ground

**When to use:**

- Project conventions that must always apply: test commands, code style, file structure
- Things Claude must never do: "never commit to main directly"
- Pointers to important files: "read ARCHITECTURE.md before making structural changes"

**When NOT to use:**

- Domain knowledge only needed sometimes → use Skills instead
- Universal preferences → use Custom Instructions
- Anything longer than a page — be ruthless about what's truly always-needed

**CLAUDE.md best practices (from Anthropic's own docs):**

- For each line, ask: "Would removing this cause Claude to make mistakes?" If not, cut it.
- Treat it like code: review it when things go wrong, prune regularly
- Use `IMPORTANT:` or `YOU MUST` to improve adherence for critical rules
- If Claude keeps asking questions that CLAUDE.md answers, the phrasing is ambiguous

---

## 7. Hooks (Claude Code only)

**What it is:** User-defined shell commands that execute automatically at specific lifecycle points in Claude Code. Unlike instructions (advisory), hooks are **deterministic** — they always run, no matter what.

**Where:** `~/.claude/settings.json` (user) or `.claude/settings.json` (project)

**Hook events:**

- `PreToolUse` — before Claude uses a tool (can block the action)
- `PostToolUse` — after a tool runs (e.g., run linter after every file edit)
- `UserPromptSubmit` — when you submit a prompt (can add context)
- `SessionStart` — when a session begins
- `ConfigChange` — when settings change (can block policy violations)

**Hook types:** shell command, HTTP POST, prompt-based (LLM evaluates), agent-based (multi-turn)

**Strengths:**

- Truly deterministic: the action happens every single time, no LLM judgement involved
- Can block actions before they execute (e.g., block `DROP TABLE` in SQL)
- Can inject context into every prompt automatically
- Can enforce team policies that Claude can't override
- Can trigger notifications, CI checks, linters, formatters

**Weaknesses:**

- Claude Code only — no equivalent elsewhere
- Requires shell scripting knowledge to write custom hooks
- Runs with your user permissions — poorly written hooks can cause damage
- No GUI — configured via JSON or the `/hooks` command

**When to use:**

- "Run eslint after every file edit, always, no exceptions"
- "Block any bash command containing `rm -rf`"
- "Send me a desktop notification when Claude needs my attention"
- "Auto-format Python files with black after every write"
- Compliance requirements that must be enforced, not requested

**When NOT to use:**

- Things that require judgement → use CLAUDE.md instructions or a Skill
- One-off tasks → just ask Claude
- Anything outside Claude Code

---

## 8. Plugins

**What it is:** Bundled packages that combine skills + connectors (MCPs) + slash commands + subagents into a single installable unit. The highest-level abstraction — a "specialist mode" for Claude.

**Where:** Customize panel. Stored locally on your machine (exact path not publicly documented by Anthropic). NOT shared with the Claude Code

**Available on:** Pro, Max, Team, Enterprise (Team/Enterprise can distribute org-wide via plugin marketplaces)

**Strengths:**

- One install gives you skills + tools + commands all configured together
- Can be built with natural language via "Plugin Create" — no coding required
- Org admins can push plugins to all users (Team/Enterprise)
- Can sync from a private GitHub repo for version-controlled plugin management
- Composable: multiple plugins can be active simultaneously

**Weaknesses:**

- Stored separately from `~/.claude/` — no sharing between tabs (same bug as skills)
- Doesn't sync across devices
- Research preview — still evolving rapidly

**When to use:**

- You want a complete specialist setup for a role or workflow (sales, legal, finance)
- Your team needs consistent tools + procedures distributed from one place
- You want to bundle MCPs + skills + slash commands for non-technical users

---

## 9. Subagents (Claude Code / API)

**What it is:** Separate Claude instances with their own context windows, system prompts, and tool permissions, spawned by the main Claude to handle discrete tasks in isolation.

**Where:** Claude Code (via `Task(...)` tool), Agent SDK

**Strengths:**

- Each subagent has its own fresh context window — keeps the main conversation clean
- Can run in parallel for multi-part tasks
- Can be given restricted tool permissions (e.g., read-only subagent for code review)
- Results are summarised back to the main agent — not all the detail bleeds back

**Weaknesses:**

- Hides context from the main agent — the main Claude can't reason about what the subagent saw
- Creates rigid, human-defined workflows if overused
- Adds complexity — most tasks don't need them
- More expensive: you're running multiple model calls

**When to use:**

- Research tasks that would bloat the main context ("investigate X in a subagent")
- Parallel workstreams on truly independent tasks
- Tasks needing restricted permissions (read-only code review)

**When NOT to use:**

- Tasks where the main agent needs to reason about the subagent's work holistically
- Simple, sequential tasks
- When a Skill would do the job — skills are lighter weight

---

## 10. Slash Commands (Claude Code)

**What it is:** Custom markdown files that create named commands you explicitly invoke with `/`. Simpler than Skills — no auto-triggering, no bundled scripts. Just a named prompt shortcut.

**Where:** `~/.claude/commands/` (global) or `.claude/commands/` (project). Files named `review.md` → `/review` command.

> Note: Custom commands have been merged into the Skills system. A file at `.claude/commands/review.md` and a skill at `.claude/skills/review/SKILL.md` both create `/review` and work the same way. Existing `commands/` files keep working.

**Strengths:**

- Dead simple to create — just a markdown file
- Explicit user control — you decide when to invoke it
- Easy to share in a repo

**Weaknesses:**

- No auto-triggering — Claude won't load it unless you call it
- No bundled scripts or supporting files (use a Skill for that)
- Claude Code only

**When to use:**

- Personal shortcuts for prompts you run frequently
- Simple team-shared workflows that don't need automation

---

## Decision Matrix: What to Reach For

| Situation                                                  | Best tool                |
| ---------------------------------------------------------- | ------------------------ |
| "Claude doesn't know my communication style"               | Custom Instructions      |
| "I keep re-explaining my role/background"                  | Memory                   |
| "I need Claude to know about this ongoing project"         | Project + Knowledge Base |
| "I keep explaining the same procedure"                     | Skill                    |
| "Claude needs to access my live database/API"              | MCP Server               |
| "I need Claude to always follow a rule in this codebase"   | CLAUDE.md                |
| "I need something to happen deterministically, every time" | Hook                     |
| "I want a complete specialist setup"                       | Plugin                   |
| "This task would eat my whole context window"              | Subagent                 |
| "I want a named shortcut for a frequent prompt"            | Slash Command            |

---

## How They Stack Together (Power User Combos)

**The solo developer setup:**

- `~/.claude/CLAUDE.md` — global coding standards
- Project `.claude/CLAUDE.md` — repo-specific rules
- `~/.claude/skills/` — reusable workflows (code review, docs, testing)
- `~/.claude.json` — MCP servers (GitHub, filesystem)
- Hooks — auto-lint, auto-format, notification on pause

**The knowledge worker setup (claude.ai):**

- Custom Instructions — tone, role, communication style
- Memory — ongoing professional context
- Projects — one per major initiative, with knowledge base docs uploaded
- Skills — brand guidelines, report formats, analysis frameworks
- Connectors (MCP) — Google Drive, Slack, Notion

**The team setup (Cowork):**

- Plugins — role-specific bundles distributed by admin
- Org-provisioned Skills — team standards enforced centrally
- Shared MCP connectors — CRM, knowledge base, ticketing
- Folder instructions — context for specific working directories

---

## Token Cost Reference

Everything has a token cost. Roughly, from always-on to on-demand:

|Layer|Token cost|When charged|
|---|---|---|
|Custom Instructions|Small, always|Every message|
|Memory|Small-medium, always|Every message|
|Project knowledge (RAG)|Variable|Retrieved on demand|
|CLAUDE.md|Medium, always|Session start, persists|
|Skill descriptions|Tiny per skill|Session start|
|Skill full content|Medium|When skill activates|
|MCP tool definitions|Medium|Session start|
|Subagent context|Full context window|Per subagent spawned|

**Key insight:** Skills are the most token-efficient way to give Claude domain expertise — only the description is loaded upfront, and the full instructions only load when the skill is actually needed.

---

## Official Resources

| Resource                       | URL                                                                              |
| ------------------------------ | -------------------------------------------------------------------------------- |
| Skills explained (Anthropic)   | https://claude.com/blog/skills-explained                                         |
| How to create skills           | https://claude.com/blog/how-to-create-skills-key-steps-limitations-and-examples  |
| Skill authoring best practices | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices |
| Claude Code best practices     | https://code.claude.com/docs/en/best-practices                                   |
| Hooks guide                    | https://code.claude.com/docs/en/hooks-guide                                      |
| Plugins (create)               | https://code.claude.com/docs/en/plugins                                          |
| Cowork plugins                 | https://support.claude.com/en/articles/13837440-use-plugins-in-cowork            |
| Anthropic skills GitHub repo   | https://github.com/anthropics/skills                                             |
| Plugin marketplace             | https://claude.com/plugins                                                       |
| MCP protocol                   | https://modelcontextprotocol.io                                                  |

---

*Return to the [Course Index](0.0-course-index.md).*