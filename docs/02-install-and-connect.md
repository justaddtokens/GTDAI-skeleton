# 02 · Install the Repo & Connect Your AI Agent

You can go from zero to a working setup in under 5 minutes, either by letting your AI agent install everything from one link (fastest) or cloning manually.

## Prerequisites

| Tool | Why You Need It | Quick Check Command |
| :--- | :--- | :--- |
| **Git** | Clone the starter repo and track your own rule changes | `git --version` |
| **Python 3.10+** | Runs the deterministic rule linter and idea intake controller | `python --version` |
| **Notion Account** | Free or paid Notion workspace for your 4-database control plane | [notion.so](https://www.notion.so) |
| **AI Coding Agent with Notion MCP** | Antigravity, Claude Code, Cursor, Codex, or Windsurf | Connect Notion MCP in your IDE |

> **Tip (Keep Sandbox Separate):** If you want to test this workflow before touching your main Notion workspace, create a free second Notion workspace (e.g., `Sandbox Lab`) and connect your Notion MCP there first.

---

## Option A: Let Your LLM Install Everything (Recommended)

Open any MCP-enabled AI coding agent (Antigravity, Claude Code, Cursor, Codex) and paste this single prompt:

```text
Clone https://github.com/justaddtokens/GTDAI-skeleton and follow INSTALL.md step-by-step to set up my bare-bones AI Operations HQ in Notion.
```

Your agent will read `INSTALL.md`, clone the repo, run the local dry-run test, check your Notion MCP connection (pausing with 2-step connect instructions if needed), and build your 4 Notion databases automatically.

---

## Option B: Manual Clone & Local Dry Run

If you prefer to clone the repo yourself first:

```bash
git clone https://github.com/justaddtokens/GTDAI-skeleton.git
cd GTDAI-skeleton
python controllers/idea_intake.py
```

You should see clean JSON output showing:
- **2 active starter rules loaded** (`R-01` and `R-02`) from `rules/active_rules.json`
- **2 standardized task cards** built from `sandbox-seed/sample_ideas.json`
- **`"hard_gates_passed": true`**
- **2 Markdown drafts** saved in `drafts/` (each stamped with a **Rule Manifest** header)
- **1 JSON receipt** saved in `receipts/`

Then open `my-ai-hq` in your AI IDE and proceed to Step 03.

---

**Next Step:** [03 · Tell Your LLM to Set Up Notion](./03-setup-notion-with-llm.md)
