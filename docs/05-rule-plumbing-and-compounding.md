# 05 · Rule Plumbing & How Your Playbook Compounds

The magic of starting with a **bare skeleton** (just 2 rules) is that you only add rules you actually care about, and every rule you add makes every future run smarter and more consistent.

---

## Hard Gates vs. Guidelines

Every row in **`01 · Rules & Playbook`** has an `Enforcement` level. Knowing the difference is the secret to reliable AI plumbing:

| Enforcement Level | Checked By | Best Used For | Example |
| :--- | :--- | :--- | :--- |
| **`Hard Gate`** | **Python code** (`controllers/rule_engine.py`) | Binary rules that must *never* be violated | Never auto-publish (`Status = In Review`), zero em dashes, banned buzzwords, max character count, required intake fields |
| **`Guideline`** | **The AI Agent (LLM)** | Nuanced voice, positioning, and creative direction | "Lead every post with a real build receipt (time spent, stack, or outcome)", "Write in first-person, plain builder tone" |

When a **`Hard Gate`** fails, `idea_intake.py` blocks the task (`Status = Blocked`) and reports the exact rule ID and violation until it is fixed. The model cannot talk its way past a Hard Gate.

---

## How to Add Your Own Rules (2 Ways)

### Way 1: Add a Row Directly in Notion
Open **`01 · Rules & Playbook`** and add a new row:
- **Rule:** `R-03 · Lead With a Real Receipt`
- **Scope:** `Content`
- **Enforcement:** `Guideline`
- **Active:** Checked
- **Instruction:** `Every social post or blog draft must open with a concrete real-world receipt (a screenshot, build time, metric, or specific problem solved) instead of a generic hook.`

On your next morning run, `morning-idea-loop` syncs Notion into `rules/active_rules.json` automatically and includes `R-03` in the **Rule Manifest**.

### Way 2: Promote an Edit into a Permanent Rule (The Compounding Loop)
Whenever you review a draft and catch something you don't like (for example, *"Stop opening my posts with questions"* or *"Always include a 3-bullet TL;DR for blog posts"*), tell your agent:

```text
Turn that preference into an active rule in Notion 01 · Rules & Playbook and sync rules/active_rules.json.
```

Now that lesson is permanent. You will never have to repeat that feedback again.

---

## Adding a Custom Code-Level Hard Gate

If you want Python to strictly enforce a new check (like banning a specific word or enforcing a character limit), add it to `rules/active_rules.json` under `checks` and add a 5-line check in `controllers/rule_engine.py`.

Every controller in `controllers/` shares `rule_engine.py`, so adding a check once protects every workflow in your repo.

---

## Inspect Any Run Visually (Glass-Box Flow Visualizer)

If you want to *see* exactly which rules loaded, how the Lead Agent passed briefs to subagents, and which Python Hard Gates passed or blocked:
1. Open the live interactive visualizer at **[gtdai-flow-visualizer.x-games.workers.dev](https://gtdai-flow-visualizer.x-games.workers.dev)**.
2. Click **Load GTDAI Receipt** in the top bar and upload or paste any JSON file from `receipts/*.json` (or test the built-in **Clean Run (PASS)** and **Violation Caught (BLOCKED)** demos).

---

## Recap: The Whole System on One Screen

1. **Notion (`01 · Rules & Playbook`)** = What you believe & enforce (visible, editable in 5 seconds).
2. **`controllers/rule_engine.py`** = Deterministic enforcement + visible **Rule Manifest** receipt.
3. **`controllers/idea_intake.py`** = Standardized morning task + draft generator.
4. **Notion (`03 · Master Tasks` + `04 · Run Log & Receipts`)** = Predictable deliverables paused in `In Review` + auditable proof of what ran.
