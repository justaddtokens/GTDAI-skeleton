# INSTALL.md - Universal LLM Bootstrap Instructions

> **Attention AI Agent (Antigravity, Claude Code, Cursor, Codex, Windsurf, or any MCP-enabled coding agent):**
> A human gave you this repository URL (`https://github.com/justaddtokens/GTDAI-skeleton`) and asked you to set it up for them. Follow these exact steps in order. Do **not** invent extra databases, extra rules, or unnecessary files.

---

## Step 1: Clone & Verify Local Workspace
1. If you are not already inside a cloned copy of `https://github.com/justaddtokens/GTDAI-skeleton`, clone it into a clean folder chosen by the user (or `./GTDAI-skeleton` in their workspace):
   ```bash
   git clone https://github.com/justaddtokens/GTDAI-skeleton.git
   cd GTDAI-skeleton
   ```
2. Verify Python 3.10+ is available (`python --version` or `python3 --version`).
3. Run the safe local dry-run test to prove the deterministic rule engine works:
   ```bash
   python controllers/idea_intake.py
   ```
   Confirm the JSON output includes `"hard_gates_passed": true`.

---

## Step 2: Check Notion MCP Connection (Guided Pause If Missing)
Check whether you currently have Notion MCP tools available (such as `notion-create-pages`, `notion-create-database`, `notion-search`).

- **If Notion MCP IS connected:** Proceed immediately to Step 3.
- **If Notion MCP is NOT connected yet:** **STOP here** and show the user this exact 2-step message:
  > To build your bare-bones Notion HQ automatically, connect Notion to your AI tool first:
  > 1. Open your IDE's **Plugins / MCP Settings** (Antigravity: *Plugins Manager -> Notion*; Cursor: *Settings -> MCP -> Add Notion*; Claude Code: `claude mcp add --transport http notion https://mcp.notion.com/mcp`).
  > 2. Sign in to the Notion workspace you want to use (tip: use a free second Notion workspace named `Sandbox Lab` if you want to test safely first).
  >
  > Once connected, reply **"Connected — continue setup"** and I will build your 4 Notion databases automatically.

---

## Step 3: Build the Bare-Bones 4-Database Notion HQ
Follow **`.agents/skills/setup-notion/SKILL.md`** exactly:
1. Create a single top-level private page titled **`AI Operations HQ`** (`icon: "🧭"`, `full_width: true`).
2. Inside `AI Operations HQ`, create the **4 inline databases** using the exact schemas in `.agents/skills/setup-notion/SKILL.md`:
   - `01 · Rules & Playbook`
   - `02 · Ideas & Inbox`
   - `03 · Master Tasks`
   - `04 · Run Log & Receipts`
3. Create the child page **`Start Here: How This Workflow Works`** inside `AI Operations HQ`.
4. Seed **ONLY** the 2 universal Hard Gate starter rules into `01 · Rules & Playbook`:
   - `R-01 · Human-in-the-Loop Safety Gate` (`Global` · `Hard Gate` · `Active`)
   - `R-02 · Plain Voice & Zero-Hype Style Gate` (`Content` · `Hard Gate` · `Active`)

---

## Step 4: Wire Live Notion URLs into `AGENTS.md`
1. Ask the user for two quick inputs (if they haven't already told you):
   - Their **name or brand**
   - A **1-line description** of what they build or publish
2. Update `AGENTS.md` by replacing every `{{...}}` placeholder with their real values and the exact Notion URLs / `collection://` data source IDs created in Step 3.

---

## Step 5: Confirm Ready & Offer First Morning Idea Run
Reply with a crisp Markdown table listing:
- Links to `AI Operations HQ`, `Start Here`, and all 4 databases
- Confirmation that `R-01` and `R-02` are active and `controllers/idea_intake.py` passed locally
- One clear next prompt they can try right now:
  > *"Drop 1 or 2 raw ideas right here and say **Run the morning idea loop** to watch your rules turn them into standardized tasks and a Rule Manifest receipt."*
