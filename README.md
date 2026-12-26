# GTDAI-skeleton (GTD + AI Operations HQ)

> **You don't manage Notion. Your LLMs do.**
> A free, bare-bones starter repo that turns Notion into the **shared brain and control panel** for all your AI tools - so every LLM you use shares your exact business rules, playbooks, brand voice, and GTD tasks.

---

## The Core Idea (3 Things That Make This Different)

1. **Zero Notion Busywork (LLM-First):** You do **not** have to sit around maintaining Notion pages. Just talk to your LLM in plain English. Your LLM writes rules, playbooks, styles, ideas, and tasks into Notion automatically from your normal conversations. You can open Notion anytime to see or tweak your company's brain - but you never have to manually manage it.
2. **One Shared Brain Across Multiple LLMs:** Almost nobody uses just one AI anymore. You might build in **Antigravity** or **Claude Code**, scout X/Twitter feeds and ideas with **GrokBot**, and brainstorm in **ChatGPT**. Because Notion is the shared brain and this repo ships universal instructions (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/hq.mdc`, `INSTALL.md`), **every LLM you connect immediately knows your business rules, tone, and active tasks** - no re-explaining yourself when you switch tools.
3. **You Don't Design Your Business in One Day (A Seed, Not a Box):** Traditional software tries to shove every business into one rigid box. This repo starts intentionally bare (4 clean Notion databases + 2 universal rules) because **it grows with your business**. Through ordinary conversations with your LLM, you only add a rule when something annoys you and only add a workflow loop when you repeat a task twice. Day by day, your system molds itself around how *your* business actually runs, getting sharper and smoother every week.
4. **Business Stays Separate From Personal Chat:** Keep asking AI for recipes, travel ideas, or random questions in your normal personal chat with zero rules attached. Opening your GTDAI workspace is like walking into the office - your company's shared Notion brain only activates when you are doing business work.

---

## Is This Helpful For You?

| Great Fit If... | Skip This If... |
| :--- | :--- |
| You use **1 or more AI tools** (Antigravity, Claude Code, Cursor, Codex, GrokBot, ChatGPT) and hate re-explaining your rules every time you start a new chat or switch models. | You only use AI for occasional one-off questions and don't want a repeatable workflow. |
| You want your rules, brand voice, and safety gates **visible in one place (Notion)**, updated automatically through conversation with your LLM. | You do not use Notion or an MCP-enabled AI coding agent. |
| You want **deterministic Python Hard Gates** checking finished drafts before `In Review` instead of hoping the model remembers. | You want a hosted SaaS app rather than a free, open-source starter repo you own 100%. |

### What Python Enforces vs. What Your AI Does (100% Honest)

| Layer | Handled By | Exact Responsibility |
| :--- | :--- | :--- |
| **Shared Brain & Visibility** | **Notion** (`01 · Rules` through `04 · Run Log`) | Holds your live rules, ideas, GTD tasks, and run receipts across all your LLMs. |
| **Hard Gates (Code-Enforced)** | **Python** (`controllers/rule_engine.py`) | Mechanically blocks violations on finished drafts: mandatory `In Review` status, zero em dashes, banned hype phrases, optional `max_chars` / `forbid_regex` / `required_sections`, plus `synced_at` staleness warnings. |
| **Creative Work & Judgment** | **Your LLMs** (Antigravity, Claude, Cursor, GrokBot, ChatGPT) | Clarifies ideas (GTD), writes substantive posts/emails/code, follows nuanced Guidelines, updates Notion, and adds new rules from your feedback. |

---

## Want Visual Control? Watch Your Rules Flow (Live Glass-Box Demo)

See exactly how the Lead Agent reads Notion rules, passes scoped briefs to subagents, and runs Python Hard Gates before `In Review`:

- **Live Interactive Visualizer:** **[gtdai-flow-visualizer.x-games.workers.dev](https://gtdai-flow-visualizer.x-games.workers.dev)**
- **Replay Your Own Runs:** Click **Load GTDAI Receipt** in the top bar and upload or paste any JSON file from `receipts/*.json` (or click the built-in **PASS** / **BLOCKED** demo buttons) to inspect which exact rules lit up and whether Python Hard Gates passed.

---

## Install in 1 Prompt (Works Across Every Major Coding Agent)

Open your AI coding agent and paste this single prompt:

```text
Clone https://github.com/justaddtokens/GTDAI-skeleton and follow INSTALL.md step-by-step to set up my bare-bones AI Operations HQ in Notion.
```

Choose **Full Mode** (4 bare databases for a fresh GTD brain) or **Lite Mode** (just `01 · Rules & Playbook` + the Python Hard Gate linter plugged into your existing Notion).

**Zero-Risk 2-Minute Local Trial (No Notion Required):**
```bash
git clone https://github.com/justaddtokens/GTDAI-skeleton.git
cd GTDAI-skeleton
python controllers/idea_intake.py
```
Runs 100% locally in safe dry-run mode with zero API keys and zero Notion edits. You can also lint any finished Markdown draft directly:
```bash
python controllers/rule_engine.py --lint drafts/<your-draft>.md --status "In Review"
```

---

## New-User Knowledgebase (Start Here)

| Guide | What You Will Learn | Time |
| :--- | :--- | :--- |
| [**01 · Why This Works**](./docs/01-why-this-works.md) | Why Notion is just the shared brain, why multi-LLM teams need one rulebook, and how 3-layer plumbing ends AI drift. | 2 min |
| [**02 · Install & Connect**](./docs/02-install-and-connect.md) | One-prompt LLM install vs. manual clone, plus connecting Notion MCP. | 3 min |
| [**03 · Set Up Notion with Your LLM**](./docs/03-setup-notion-with-llm.md) | What the setup prompt builds in Notion and your 30-second verification checklist. | 2 min |
| [**04 · Morning Idea Loop**](./docs/04-morning-idea-loop.md) | Turn 1 to 5 raw morning ideas into GTD-clarified tasks, finished drafts linted by Python, and Rule Manifest receipts. | 3 min |
| [**05 · Rule Plumbing & Compounding**](./docs/05-rule-plumbing-and-compounding.md) | Hard Gates vs. Guidelines, adding custom regex/length gates, and turning 1 conversation into permanent rules. | 3 min |

---

## Repository Map

```text
GTDAI-skeleton/
├── INSTALL.md                                 # Universal LLM bootstrap (Full Mode or Lite Mode)
├── AGENTS.md                                  # Bare-bones Operations Constitution (Antigravity / Codex)
├── CLAUDE.md                                  # Thin shim -> AGENTS.md (Claude Code)
├── .cursor/rules/hq.mdc                       # Thin shim -> AGENTS.md (Cursor)
├── README.md                                  # You are here
├── docs/                                      # Complete 5-part New-User Knowledgebase
│   ├── 01-why-this-works.md
│   ├── 02-install-and-connect.md
│   ├── 03-setup-notion-with-llm.md
│   ├── 04-morning-idea-loop.md
│   └── 05-rule-plumbing-and-compounding.md
├── rules/
│   └── active_rules.json                      # Local rule cache synced from Notion (with synced_at timestamp)
├── controllers/
│   ├── base_controller.py                     # Shared dry-run lock & receipt writer
│   ├── rule_engine.py                         # Rule loader, staleness checker, Rule Manifest & --lint CLI
│   └── idea_intake.py                         # Standardized Morning Idea -> Task + Draft scaffold (Today=False default)
├── .agents/
│   └── skills/
│       ├── setup-notion/SKILL.md              # One-prompt Notion bare skeleton builder
│       ├── onboard-business/SKILL.md          # 5-minute conversation to mold this skeleton to ANY business
│       ├── morning-idea-loop/SKILL.md         # Daily GTD Capture -> Clarify -> Draft -> Hard-Gate Lint
│       ├── weekly-review/SKILL.md             # 5-minute GTD Reflect sweep & rule promotion
│       ├── daily-ops/SKILL.md                 # GTD & Kanban operating basics
│       └── brand-voice/SKILL.md               # Optional brand voice starter template
├── notion/
│   └── WORKSPACE_BLUEPRINT.md                 # Exact 4-Database Bare Skeleton schema reference
└── sandbox-seed/
    └── sample_ideas.json                      # Sample morning ideas for dry-run testing
```
