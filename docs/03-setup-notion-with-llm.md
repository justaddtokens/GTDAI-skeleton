# 03 · Tell Your LLM to Set Up Notion (One Prompt)

You do **not** need to build databases by hand or duplicate messy templates. This repo includes a dedicated setup skill (`.agents/skills/setup-notion/SKILL.md`) that tells your AI agent the exact bare-bones workspace to build.

## Step 1: Copy and Paste This Exact Prompt

Open a new chat inside your `my-ai-hq` workspace and send:

```text
Follow .agents/skills/setup-notion/SKILL.md to set up my bare-bones AI Operations HQ in Notion from scratch.
Create the root hub, the 4 databases, the Start Here guide, and seed ONLY the 2 starter rules (R-01 and R-02).
When finished, update AGENTS.md with my new live Notion URLs and show me a summary table of the links.
```

## Step 2: What Your Agent Will Build (Zero Clutter)

In about 30 seconds, your agent will create **one** clean top-level page in Notion:

```text
AI Operations HQ
├── Start Here: How This Workflow Works   (Quick-reference page)
├── 01 · Rules & Playbook                 (Pre-loaded with ONLY R-01 and R-02)
├── 02 · Ideas & Inbox                    (Empty, ready for morning ideas)
├── 03 · Master Tasks                     (Empty Kanban, ready for consistent cards)
└── 04 · Run Log & Receipts               (Empty audit log for Rule Manifests)
```

## Step 3: Verify Your Setup (30-Second Checklist)

Before you start creating content, check these 4 things:

- [ ] **Open `AI Operations HQ` in Notion:** You see the 4 inline databases and the `Start Here` page with zero floating pages in your sidebar.
- [ ] **Check `01 · Rules & Playbook`:** Exactly 2 rows exist (`R-01 · Human-in-the-Loop Safety Gate` and `R-02 · Plain Voice & Zero-Hype Style Gate`), both with `Active` checked and `Enforcement = Hard Gate`.
- [ ] **Check `AGENTS.md` locally:** The `{{NOTION_*}}` placeholders are replaced with your real Notion URLs and `collection://` data source IDs.
- [ ] **Fill in Section 1 of `AGENTS.md`:** Add your name/brand and a 1-line description of what you build or do.

You now have a completely clean, bare-bones control plane connected to your AI agent.

---

**Next Step:** [04 · Your 5-Minute Morning Idea Loop](./04-morning-idea-loop.md)
