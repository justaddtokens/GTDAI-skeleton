# Notion Workspace Blueprint (Universal 4-Database Bare Skeleton)

## Golden Rule: One Clean Control Plane (No Floating Pages)
Every piece of your AI workflow lives in **one** clean root hub (**AI Operations HQ**) containing **4 minimal databases** and a **Start Here** guide. No clutter, no scattered prompts, and zero guesswork about what rules the model used.

If you want to test mock data or client demos, create a second free Notion workspace named `Sandbox Lab` so test runs never touch your real workspace.

---

## The 4-Database Bare Skeleton

| Database | Purpose | Core Properties |
| :--- | :--- | :--- |
| **01 · Rules & Playbook** | Single source of truth for your voice, safety gates, and formatting rules | `Rule` (Title), `Scope` (`Global / Content / Visual / Tasks / Code`), `Enforcement` (`Hard Gate / Guideline`), `Active` (Checkbox), `Instruction` (Text) |
| **02 · Ideas & Inbox** | Raw morning brain dumps, social hooks, blog topics, and feature sparks | `Idea` (Title), `Type` (`Social Post / Blog / Essay / Video / Short / Product / Feature / Other`), `Stage` (`Raw / Triaged / In Production / Shipped / Parked`), `Notes` (Text) |
| **03 · Master Tasks** | Standardized Kanban for every deliverable (always pauses in `In Review`) | `Task` (Title), `Status` (`Backlog / Ready / In Progress / In Review / Blocked / Done`), `Mode` (`Agent-Ready / Co-Pilot / Human-Only`), `Type`, `Rules Applied`, `Output`, `Blocker`, `Today` |
| **04 · Run Log & Receipts** | Auditable log proving which rules ran and whether Hard Gates passed | `Run` (Title), `Workflow`, `Rules Loaded`, `Hard Gates Passed`, `Dry Run`, `Output Path`, `Notes`, `Timestamp` |

## Day-1 Starter Seed (Intentionally Bare)
When your AI agent builds this workspace via `.agents/skills/setup-notion/SKILL.md`, it pre-loads **only 2 universal Hard Gate rules** into **01 · Rules & Playbook**:
1. **`R-01 · Human-in-the-Loop Safety Gate`** (`Global` · `Hard Gate`): Never auto-publish or send externally; always pause in `In Review`.
2. **`R-02 · Plain Voice & Zero-Hype Style Gate`** (`Content` · `Hard Gate`): Plain, direct human language; zero AI hype buzzwords; zero em dashes.

Every additional rule you add is your own business logic, added one row at a time as your workflow compounds.
