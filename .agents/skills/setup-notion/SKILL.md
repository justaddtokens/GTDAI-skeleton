---
name: setup-notion
description: One-command setup skill that builds the bare-bones 4-database AI Operations HQ inside a user's Notion workspace, creates the Start Here guide, seeds 2 universal starter rules (R-01 and R-02), and writes the resulting Notion URLs back into AGENTS.md. Activate whenever a user says "set up my Notion", "initialize Notion HQ", or "build the Notion skeleton".
---

# Setup Notion HQ (Bare Skeleton Bootstrap)

Run this skill once after cloning the repository and connecting your Notion MCP server.

## Step 1: Create the Root Hub Page
Create a clean top-level private page titled **`AI Operations HQ`** (`icon: "🧭"`, `full_width: true`) with a short callout explaining the 4-database loop.

## Step 2: Create the 4 Bare-Bones Inline Databases
Inside `AI Operations HQ`, create these exact 4 inline databases:

1. **`01 · Rules & Playbook`**
   ```sql
   CREATE TABLE (
     "Rule" TITLE,
     "Scope" SELECT('Global':gray, 'Content':orange, 'Visual':purple, 'Tasks':blue, 'Code':green),
     "Enforcement" SELECT('Hard Gate':red, 'Guideline':yellow),
     "Active" CHECKBOX,
     "Instruction" RICH_TEXT,
     "Updated" LAST_EDITED_TIME
   )
   ```
2. **`02 · Ideas & Inbox`**
   ```sql
   CREATE TABLE (
     "Idea" TITLE,
     "Type" SELECT('Social Post':orange, 'Blog / Essay':blue, 'Video / Short':purple, 'Product / Feature':green, 'Other':gray),
     "Stage" SELECT('Raw':gray, 'Triaged':yellow, 'In Production':blue, 'Shipped':green, 'Parked':brown),
     "Notes" RICH_TEXT,
     "Created" CREATED_TIME
   )
   ```
3. **`03 · Master Tasks`**
   ```sql
   CREATE TABLE (
     "Task" TITLE,
     "Status" STATUS('Backlog':gray:to_do, 'Ready':default:to_do, 'In Progress':blue:in_progress, 'In Review':yellow:in_progress, 'Blocked':red:in_progress, 'Done':green:complete),
     "Mode" SELECT('Agent-Ready':blue, 'Co-Pilot':purple, 'Human-Only':orange),
     "Type" SELECT('Content':orange, 'Ops':gray, 'Build':green, 'Research':blue),
     "Rules Applied" RICH_TEXT,
     "Output" RICH_TEXT,
     "Blocker" RICH_TEXT,
     "Today" CHECKBOX,
     "Updated" LAST_EDITED_TIME
   )
   ```
4. **`04 · Run Log & Receipts`**
   ```sql
   CREATE TABLE (
     "Run" TITLE,
     "Workflow" RICH_TEXT,
     "Rules Loaded" RICH_TEXT,
     "Hard Gates Passed" CHECKBOX,
     "Dry Run" CHECKBOX,
     "Output Path" RICH_TEXT,
     "Notes" RICH_TEXT,
     "Timestamp" CREATED_TIME
   )
   ```

## Step 3: Create the `Start Here: How This Workflow Works` Page
Create a child page inside `AI Operations HQ` titled **`Start Here: How This Workflow Works`** explaining:
- The 3-layer separation (Visible Rules, Deterministic Plumbing, Creative Execution)
- The 5-Minute Morning Loop
- The 2 starter rules (`R-01` and `R-02`)

## Step 4: Seed ONLY the 2 Universal Starter Rules
Keep the workspace completely bare. Add only these 2 rows into **`01 · Rules & Playbook`**:
1. **`R-01 · Human-in-the-Loop Safety Gate`** (`Scope: Global`, `Enforcement: Hard Gate`, `Active: checked`):
   *"Never auto-publish social posts, send external emails/DMs, or push production deploys without human sign-off. Always save the draft, attach the Rule Manifest receipt, and set task Status to In Review."*
2. **`R-02 · Plain Voice & Zero-Hype Style Gate`** (`Scope: Content`, `Enforcement: Hard Gate`, `Active: checked`):
   *"Write in plain, direct, human language. Zero AI hype or clickbait buzzwords (game-changer, mind-blown, revolutionize, unlock the power, delve). Never use em dashes; use periods, commas, colons, parentheses, or short hyphens instead."*

## Step 5: Wire the Live URLs into `AGENTS.md`
Replace the `{{NOTION_*}}` placeholders in `AGENTS.md` with the exact page URL and `collection://` data source URLs returned in Steps 1 and 2, then confirm completion in a crisp Markdown table showing all 4 database links.
