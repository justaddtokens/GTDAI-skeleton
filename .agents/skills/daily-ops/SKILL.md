---
name: daily-ops
description: Standard operating procedures for daily triage, GTD task organization, Kanban claiming, Cost Gates, and Review Safety Gates.
---

# Daily Operations Skill

## 1. GTD Mapping
- `Backlog` = Someday / Maybe
- `Ready` = Clarified Next Actions (deliverable-sized, clear acceptance criteria)
- `In Review` / `Blocked` = Waiting For (human approval, client reply, or credential)
- `Playbook` = Reference (proven reusable business rules)

## 2. Claiming & Attribution
Before starting any task card:
1. Set `Model` and `Agent` (`<Model> · <Role>`).
2. Move `Status` to `In Progress`.
3. On completion, attach `Output` (draft link, staging URL, or PR) and move `Status` to `In Review`.

## 3. Pre-Execution Gates
- **Cost Gate:** Confirm any paid fee, API cost, or store fee before building paid assets.
- **Audit First:** Inspect real files, real database rows, and real config before proposing edits.
- **Duration Over Clock Slots:** Estimate work in self-contained blocks (`10 min`, `30 min`, `1 hr`) rather than rigid clock timestamps unless the owner asks for a calendar schedule.
