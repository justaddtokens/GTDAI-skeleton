# GTDAI-skeleton (GTD + AI Operations HQ)

> A clean, bare-bones starter repository for running AI agents with **visible Notion rules**, **deterministic Python Hard Gates**, and **predictable GTD morning workflows**.

Stop guessing how your AI model will behave every morning. **GTDAI-skeleton** separates **visible rules** (Notion), **deterministic plumbing** (Python controllers & schemas), and **creative execution** (your LLM) so every idea turns into the exact same task structure, checked against your rules, with a receipt proving what ran.

---

## Is This Helpful For You?

| Great Fit If... | Skip This If... |
| :--- | :--- |
| You drop ideas into AI and feel frustrated when tasks, formatting, or tone come out differently every day. | You only use AI for occasional one-off chat questions and don't want a repeatable workflow. |
| You want your business rules, brand voice, and safety guardrails **visible in one Notion table** instead of buried in chat history. | You do not use Notion or an AI coding agent (Antigravity, Claude Code, Cursor, Codex, Windsurf). |
| You want **code-level Hard Gates** (zero em dashes, zero banned hype words, mandatory `In Review` pause) enforced in Python rather than hoping the LLM remembers. | You are looking for a hosted SaaS app rather than a lightweight open-source starter repo you own and customize. |

**Zero-Risk 2-Minute Local Trial (No Notion Required):** Clone the repo and run `python controllers/idea_intake.py`. It runs 100% locally in safe dry-run mode with zero API keys and zero Notion edits so you can inspect the standardized task JSON, **Rule Manifest**, and Hard Gate linter before connecting anything.

---

## Install in 1 Prompt (Works in Antigravity, Claude Code, Cursor & Codex)

You do **not** need a proprietary plugin or manual Notion setup. Open your AI coding agent and paste this exact prompt:

```text
Clone https://github.com/justaddtokens/GTDAI-skeleton and follow INSTALL.md step-by-step to set up my bare-bones AI Operations HQ in Notion.
```

Your AI agent will automatically:
1. Clone the repo and verify Python + the local rule linter (`controllers/idea_intake.py`).
2. Check if your Notion MCP is connected (and pause with exact 2-step instructions if it isn't yet).
3. Build your clean 4-database **AI Operations HQ** in Notion with ONLY **2 universal starter rules** (`R-01` and `R-02`) and a **Start Here** guide.
4. Wire your live Notion URLs into `AGENTS.md` so every future chat starts ready.

*(Cross-LLM shims are already included: `AGENTS.md` for Antigravity/Codex, `CLAUDE.md` for Claude Code, and `.cursor/rules/hq.mdc` for Cursor all point to the same single source of truth.)*

---

## New-User Knowledgebase (Start Here)

Read these 5 short guides in order to understand **why** this works and **how** to run it every morning:

| Guide | What You Will Learn | Time |
| :--- | :--- | :--- |
| [**01 · Why This Works**](./docs/01-why-this-works.md) | Why "slot-machine AI" stalls you out, and how 3-layer rule plumbing makes you 10x more productive. | 2 min |
| [**02 · Install & Connect**](./docs/02-install-and-connect.md) | One-prompt LLM install vs. manual clone, plus connecting Notion MCP. | 3 min |
| [**03 · Set Up Notion with Your LLM**](./docs/03-setup-notion-with-llm.md) | What the setup prompt builds in Notion and your 30-second verification checklist. | 2 min |
| [**04 · Morning Idea Loop**](./docs/04-morning-idea-loop.md) | Turn 1 to 5 raw morning ideas into standardized tasks, drafts in `In Review`, and Rule Manifest receipts. | 3 min |
| [**05 · Rule Plumbing & Compounding**](./docs/05-rule-plumbing-and-compounding.md) | Hard Gates vs. Guidelines, adding your own brand rules, and promoting edits into permanent playbook rules. | 3 min |

---

## Quick Local Test (100% Safe Dry Run)

Test the deterministic rule engine and morning idea intake right now:

```bash
python controllers/idea_intake.py
```

Or pass your own single idea directly:

```bash
python controllers/idea_intake.py --idea "How I use Notion rules to keep AI consistent" --type "Social Post"
```

---

## Repository Map

```text
GTDAI-skeleton/
├── INSTALL.md                                 # Universal LLM bootstrap instructions (start here)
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
│   └── active_rules.json                      # Local rule cache synced from Notion (pre-seeded with R-01 & R-02)
├── controllers/
│   ├── base_controller.py                     # Shared dry-run lock & receipt writer
│   ├── rule_engine.py                         # Live rule loader, Rule Manifest builder & Hard Gate linter
│   └── idea_intake.py                         # Deterministic Morning Idea -> Task + Draft pipeline
├── .agents/
│   └── skills/
│       ├── setup-notion/SKILL.md              # One-prompt Notion 4-DB bare skeleton builder
│       ├── morning-idea-loop/SKILL.md         # Daily morning idea-to-task + receipt loop
│       ├── daily-ops/SKILL.md                 # GTD & Kanban operating basics
│       ├── brand-voice/SKILL.md               # Optional brand voice starter template
│       └── onboard-business/SKILL.md          # Optional 5-minute business onboarding interview
├── notion/
│   └── WORKSPACE_BLUEPRINT.md                 # Exact 4-Database Bare Skeleton schema reference
└── sandbox-seed/
    └── sample_ideas.json                      # Sample morning ideas for dry-run testing
```
