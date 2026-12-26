---
name: morning-idea-loop
description: Deterministic morning workflow that syncs active rules from Notion 01 · Rules & Playbook, turns 1 or more raw ideas into standardized 03 · Master Tasks cards and rule-checked drafts via controllers/idea_intake.py, and logs an auditable receipt in 04 · Run Log & Receipts. Activate whenever the user drops morning ideas or asks to run the morning idea loop.
---

# Morning Idea Loop (Deterministic Idea -> Tasks + Drafts)

Use this skill every morning (or anytime the user drops 1 or more raw ideas) so every task and draft is produced with the **exact same structure, rules, and verification receipt**.

## Step 1: Sync Live Rules from Notion (Zero Drift)
1. Query **`01 · Rules & Playbook`** in Notion (`Active = checked`).
2. Sync those active rules into `rules/active_rules.json` so local Python controllers run against the exact same live rules the user sees in Notion.

## Step 2: Collect Raw Ideas
- Gather ideas either from the user's message OR by querying **`02 · Ideas & Inbox`** where `Stage = Raw`.
- For each idea, capture: `idea` (title), `type` (`Social Post`, `Blog / Essay`, `Video / Short`, `Product / Feature`, or `Other`), and `notes`.

## Step 3: Run Deterministic Intake + Hard Gate Linter
1. Save the morning ideas batch to a JSON file or pass directly to `controllers/idea_intake.py`:
   ```bash
   python controllers/idea_intake.py --input <ideas.json>
   ```
2. Verify that `hard_gates_passed` is `true` in the returned JSON.
   - If any Hard Gate fails (for example, an em dash or banned hype phrase slipped in), fix the draft text and re-run `idea_intake.py` until `hard_gates_passed` is `true`.

## Step 4: Write Standardized Cards & Receipt to Notion
1. For each processed idea, create a row in **`03 · Master Tasks`** using the exact fields produced by `idea_intake.py` (`Task`, `Status = In Review`, `Mode`, `Type`, `Rules Applied`, `Output`, `Today = checked`).
2. Update the source row in **`02 · Ideas & Inbox`** to `Stage = Triaged` (or `In Production`).
3. Log 1 summary row in **`04 · Run Log & Receipts`** with `Workflow = idea_intake`, `Rules Loaded = <manifest summary>`, `Hard Gates Passed = checked`, and `Output Path = <receipt path>`.

## Step 5: Present a Crisp Summary Table + Compounding Prompt
Reply to the user with:
- A Markdown table of every task created (`Task | Type | Status | Draft Path | Rules Applied`)
- The **Rule Manifest** proving which rules governed the run
- One closing prompt: *"If you tweak anything in these drafts and want that preference permanent, tell me to promote it to `01 · Rules & Playbook`."*
