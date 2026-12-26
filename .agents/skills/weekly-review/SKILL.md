---
name: weekly-review
description: 5-minute GTD Reflect loop. Sweeps stale In Review and Blocked cards in Notion 03 · Master Tasks, prunes Someday/Maybe items in 02 · Ideas & Inbox, and promotes repeated edits or friction points into permanent rules in 01 · Rules & Playbook. Activate whenever the user says "run weekly review", "clean up my board", or "reflect on this week".
---

# Weekly Review Skill (5-Minute GTD Reflect Loop)

Run this once a week (or anytime your board feels noisy). The user never has to manually groom Notion - you do the sweep and present 3 crisp decisions.

## Step 1: Audit Waiting-For & Active Cards (`03 · Master Tasks`)
1. Query **`03 · Master Tasks`** for cards stuck in `In Review` or `Blocked` for more than 3 days, plus any `Today = checked` cards left over from earlier in the week.
2. Uncheck `Today` on finished or deferred cards so tomorrow starts clean.

## Step 2: Prune Raw Ideas (`02 · Ideas & Inbox`)
1. Query **`02 · Ideas & Inbox`** where `Stage = Raw` or `Parked`.
2. Group them into: **Promote to Next Action**, **Keep Parked**, or **Archive**.

## Step 3: Compound the Playbook (`01 · Rules & Playbook`)
1. Review recent runs in **`04 · Run Log & Receipts`** (and any edits the user made this week across Antigravity, Claude Code, Cursor, GrokBot, or ChatGPT).
2. Propose **1 to 3 concrete new rules** to add to **`01 · Rules & Playbook`** (and sync `rules/active_rules.json` with a fresh `synced_at` timestamp).

## Step 4: Present a 3-Section Weekly Brief
Reply with a crisp table covering:
1. **Shipped This Week** (`Done` cards)
2. **Stale Waiting-For Items Needing a 10-Second Decision** (`In Review` / `Blocked`)
3. **Proposed Playbook Upgrades** (exact 1-line rules ready to add to `01 · Rules & Playbook` on the user's "yes")
