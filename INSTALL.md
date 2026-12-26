# INSTALL.md - Universal LLM Bootstrap Instructions

> **Attention AI Agent (Antigravity, Claude Code, Cursor, Codex, Windsurf, or any MCP-enabled coding agent):**
> A human gave you this repository URL (`https://github.com/justaddtokens/GTDAI-skeleton`) and asked you to set it up for them.
> **Core Principle:** The user does **not** manage Notion manually - you (and any other LLMs they connect, like GrokBot or ChatGPT) use Notion as the company's shared brain. Follow these exact steps in order.

---

## Step 1: Clone & Verify Local Workspace
1. If you are not already inside a cloned copy of `https://github.com/justaddtokens/GTDAI-skeleton`, clone it into a clean folder:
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
  > To set up your shared Notion brain automatically, connect Notion to your AI tool first:
  > 1. Open your IDE's **Plugins / MCP Settings** (Antigravity: *Plugins Manager -> Notion*; Cursor: *Settings -> MCP -> Add Notion*; Claude Code: `claude mcp add --transport http notion https://mcp.notion.com/mcp`).
  > 2. Sign in to the Notion workspace you want to use (tip: use a free second Notion workspace named `Sandbox Lab` if you want to test safely first).
  >
  > Once connected, reply **"Connected - continue setup"** and I will build your Notion brain automatically.

---

## Step 3: Ask Mode (Full 4-DB Brain vs. Lite 1-DB Rules)
Briefly ask the user which mode they want (default to **Full Mode** if they said "set up everything"):
- **Full Mode (Recommended for a clean start):** Build the complete bare 4-database **AI Operations HQ** (`01 · Rules & Playbook`, `02 · Ideas & Inbox`, `03 · Master Tasks`, `04 · Run Log & Receipts`) + `Start Here` guide using **`.agents/skills/setup-notion/SKILL.md`**.
- **Lite Mode (For existing Notion setups):** Create **only** `01 · Rules & Playbook` (pre-seeded with `R-01` and `R-02`) so their LLMs and `controllers/rule_engine.py --lint` can enforce rules without adding extra task databases.

In both modes, seed **ONLY** the 2 universal Hard Gate starter rules (`R-01 · Human-in-the-Loop Safety Gate` and `R-02 · Plain Voice & Zero-Hype Style Gate`).

---

## Step 4: Wire Live Notion URLs into `AGENTS.md`
1. Update `AGENTS.md` by replacing every `{{...}}` placeholder with the exact Notion URLs and `collection://` data source IDs created in Step 3.
2. Note for **Multi-LLM Users**: Tell the user that any other LLM they connect to this Notion workspace (e.g., GrokBot for X feed scouting, ChatGPT for brainstorming, Claude Code/Cursor for coding) can now read the exact same `01 · Rules & Playbook` and drop ideas into `02 · Ideas & Inbox` immediately.

---

## Step 5: Offer the 5-Minute Business Tailoring Conversation
Reply with a crisp Markdown table of their new Notion links and offer their next move:
> *"Your bare-bones Notion brain is live - and you never have to manage it by hand. Want to spend 5 minutes right now tailoring it to your exact business (`.agents/skills/onboard-business/SKILL.md`), or drop 1–2 raw ideas and run the morning idea loop?"*
