# 04 · Your 5-Minute Morning Idea Loop

This is the daily routine that eliminates hesitation. Whether you have **1 idea** or **5 ideas** in the morning, the plumbing runs the exact same way every time.

## The Morning Flow (Step by Step)

### 1. Capture Your Raw Ideas (1 Minute)
Do whichever is faster for you:
- **Option A (In Notion):** Add 1 to 5 rows to **`02 · Ideas & Inbox`** with `Stage = Raw`, pick a `Type` (`Social Post`, `Blog / Essay`, `Video / Short`, `Product / Feature`), and drop a rough sentence in `Notes`.
- **Option B (In Chat):** Just brain-dump your ideas directly to your agent.

### 2. Trigger the Deterministic Loop (10 Seconds)
Send this prompt to your AI agent:

```text
Run the morning idea loop (.agents/skills/morning-idea-loop/SKILL.md) on my new ideas.
```

### 3. Watch What Happens Under the Hood (No Guesswork)
Your agent does **not** freewheel. It runs a fixed 4-step sequence:

1. **Syncs live rules:** Reads every `Active` row from Notion **`01 · Rules & Playbook`** into `rules/active_rules.json`.
2. **Runs Python plumbing (`controllers/idea_intake.py`):**
   - Converts each idea into the **exact same** `03 · Master Tasks` card schema (`Task`, `Status`, `Mode`, `Type`, `Rules Applied`, `Output`, `Today`).
   - Generates a structured Markdown draft in `drafts/YYYY-MM-DD-<slug>.md`.
   - Runs **code-level Hard Gate checks** (verifying zero em dashes, zero banned hype words, and `Status = In Review`).
3. **Stamps a visible Rule Manifest:** Writes a receipt header at the top of every draft and saves a JSON audit receipt in `receipts/`.
4. **Updates Notion:** Creates your standardized cards in **`03 · Master Tasks`** (paused in `In Review`), marks the ideas as `Triaged` in **`02 · Ideas & Inbox`**, and logs 1 row in **`04 · Run Log & Receipts`**.

### 4. Review with Total Confidence (3 Minutes)
You get a crisp summary table back in chat:

| Task | Type | Status | Draft Path | Rules Applied |
| :--- | :--- | :--- | :--- | :--- |
| `[Social Post] Why visible rules beat prompts` | Content | `In Review` | `drafts/2026-12-26-why-visible-rules.md` | `R-01 (Global · Hard Gate), R-02 (Content · Hard Gate)` |

Nothing was published behind your back. Every card has the exact same fields. Every draft shows which rules governed it.

---

**Next Step:** [05 · Rule Plumbing & How Your Playbook Compounds](./05-rule-plumbing-and-compounding.md)
