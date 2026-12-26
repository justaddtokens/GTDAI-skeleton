# AGENTS.md - AI Operations HQ (Bare Skeleton)

> Master operating constitution for your AI workspace. Loaded automatically by your AI agent on every session so every task, draft, and workflow follows the exact same rules.

## 1. Workspace Identity
- **Owner / Brand:** `{{YOUR_NAME_OR_BRAND}}`
- **One-Line Focus:** `{{WHAT_YOU_BUILD_OR_DO}}`
- **Environment:** `PRODUCTION` | `SANDBOX`

## 2. Notion Control Plane (Single Source of Truth)
*Run the `setup-notion` skill (`.agents/skills/setup-notion/SKILL.md`) and your agent will create these 4 databases and fill in your URLs automatically.*

- **Root Hub (AI Operations HQ):** `{{NOTION_HUB_URL}}`
- **01 · Rules & Playbook:** `{{NOTION_RULES_DS}}`
- **02 · Ideas & Inbox:** `{{NOTION_IDEAS_DS}}`
- **03 · Master Tasks:** `{{NOTION_TASKS_DS}}`
- **04 · Run Log & Receipts:** `{{NOTION_RUNLOG_DS}}`

**Zero Floating Pages Rule:** Never create loose pages at the Notion workspace root. Every record lives inside one of the 4 databases above.

## 3. Universal Starter Rules (Bare Minimum)
This skeleton starts intentionally bare with **2 universal Hard Gates** (mirrored in Notion `01 · Rules & Playbook` and `rules/active_rules.json`):

1. **R-01 · Human-in-the-Loop Safety Gate (Hard Gate · Global):** Never auto-publish social posts, send external emails/DMs, or push production deploys without human sign-off. Always save the draft, attach the Rule Manifest receipt, and set task `Status = In Review`.
2. **R-02 · Plain Voice & Zero-Hype Style Gate (Hard Gate · Content):** Write in plain, direct, human language. Zero AI hype or clickbait buzzwords (`game-changer`, `mind-blown`, `revolutionize`, `unlock the power`, `delve`). Never use em dashes; use periods, commas, colons, parentheses, or short hyphens instead.

*Add your own brand voice, pricing floors, or content rules in Notion `01 · Rules & Playbook` as you go. Every run reads active rules from there.*

## 4. Standard Workflows (Skills & Controllers)
- **First-Time Setup:** `.agents/skills/setup-notion/SKILL.md` ("Set up my Notion HQ")
- **Morning Idea Loop:** `.agents/skills/morning-idea-loop/SKILL.md` ("Run the morning idea loop on my ideas")
- **Deterministic Rule Engine & Linter:** `controllers/rule_engine.py` + `controllers/idea_intake.py`
- **Full New-User Knowledgebase:** `docs/` (`01-why-this-works.md` through `05-rule-plumbing-and-compounding.md`)

## 5. Mandatory Receipt Rule (Business Deliverables Only)
- **Casual Q&A Bypass:** If the user asks a quick personal or informational question (e.g., recipes, definitions, quick brainstorming), answer naturally without logging to Notion or running Python Hard Gates.
- **Business Deliverables:** Every business workflow run (ideas, tasks, client drafts, reports) must:
  1. Compile active rules from Notion `01 · Rules & Playbook` (synced to `rules/active_rules.json`).
  2. Pass deterministic Hard Gate checks via `controllers/rule_engine.py`.
  3. Stamp a visible **Rule Manifest** onto the output and log a row in **04 · Run Log & Receipts**.
