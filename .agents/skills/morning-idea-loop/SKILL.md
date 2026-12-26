---
name: morning-idea-loop
description: Deterministic GTD morning workflow that syncs active rules from Notion 01 · Rules & Playbook, clarifies 1 or more raw ideas into Next Actions vs. Projects vs. Someday/Maybe, writes real drafts, runs Python Hard Gate linting via rule_engine.py --lint, and logs an auditable receipt in 04 · Run Log & Receipts.
---

# Morning Idea Loop (GTD Capture -> Clarify -> Draft -> Hard-Gate Verify)

Use this skill every morning (or anytime the user drops 1 or more raw ideas in chat or Notion). The user never has to manually manage Notion - you read, clarify, write, lint, and update Notion automatically.

## Step 1: Sync Live Rules from Notion (Zero Drift)
1. Query **`01 · Rules & Playbook`** in Notion (`Active = checked`).
2. Sync those active rules into `rules/active_rules.json` and update `"synced_at"` to the current UTC ISO timestamp so `rule_engine.py` knows the cache is fresh.

## Step 2: Collect & Clarify Raw Ideas (Real GTD Triage)
Gather ideas from the user's message OR from **`02 · Ideas & Inbox`** (`Stage = Raw`). Before creating tasks, **clarify each idea** into one of 3 buckets:
- **Single Next Action** (can be drafted/done in one sitting) -> scaffold with `idea_intake.py`, write the real draft, and set `Status = In Review`.
- **Multi-Step Project** (e.g., *"Expand into a second location"* or *"Launch a referral program"*) -> define the 1-sentence desired outcome and create **only the first concrete Next Physical Action** (do NOT dump vague multi-month projects into `Today`).
- **Someday / Maybe** (interesting spark, not urgent) -> keep in `02 · Ideas & Inbox` (`Stage = Parked`) or `03 · Master Tasks` (`Status = Backlog`, `Today = unchecked`).

Only pass `--today` for the **top 1 to 3 priorities** the user actually wants to focus on today.

## Step 3: Scaffold, Write Substantive Draft & Hard-Gate Lint
1. Run `python controllers/idea_intake.py --input <ideas.json>` (add `--today` only for today's top priorities) to create standardized task payloads and stamped draft files.
2. **Write the real, substantive content** (social post, newsletter, script, email, or research brief) inside each draft file following all active `Guideline` and `Hard Gate` rules from `01 · Rules & Playbook`.
3. **Run the Python Hard-Gate Linter on every finished draft:**
   ```bash
   python controllers/rule_engine.py --lint drafts/<filename>.md --status "In Review"
   ```
   If the linter exits non-zero (for example, an em dash, banned hype phrase, or forbidden regex slipped in), fix the draft and re-run `--lint` until it exits `0` (`passed: true`).

## Step 4: Update Notion (Your Company's Shared Brain)
1. Create standardized rows in **`03 · Master Tasks`** (`Task`, `Status = In Review`, `Mode`, `Type`, `Rules Applied`, `Output`, `Today` checked ONLY for today's top priorities).
2. Update processed rows in **`02 · Ideas & Inbox`** to `Stage = Triaged` (or `In Production`).
3. Log 1 summary row in **`04 · Run Log & Receipts`** with `Workflow = morning_idea_loop`, `Rules Loaded = <manifest summary>`, `Hard Gates Passed = checked`, and `Output Path = <receipt path>`.

## Step 5: Present a Crisp Summary Table + Compounding Prompt
Reply with:
- A Markdown table (`Task | Clarified Bucket | Today? | Status | Draft Path | Hard Gates`)
- The **Rule Manifest** (including `synced_at`) proving which rules governed the run
- One closing line: *"If you tweak anything in these drafts, just tell me in plain English and I'll add it as a permanent rule in your Notion brain so every LLM you use follows it next time."*
