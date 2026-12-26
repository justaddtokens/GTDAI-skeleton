---
name: onboard-business
description: Interactive 5-minute setup interview to customize this hq-skeleton repository for a real business or a disposable sandbox mock company.
---

# Business Onboarding Interview Skill

Run this interview whenever cloning `hq-skeleton` for a new company or client sandbox:

1. **Environment Check:** Ask whether this instance is `PRODUCTION` (real company) or `SANDBOX` (mock company for testing/demos). Confirm it points to a dedicated Notion workspace so mock data never touches production.
2. **Core Identity:** Collect Business Name, Industry, Core Offer, Service Area, and Ideal Customer.
3. **Non-Negotiable Rules:** Collect Pricing Floor, Max Discount without approval, Required Intake Fields, and Industry Compliance constraints (e.g., Fair Housing, HIPAA non-PHI boundary, legal disclaimers).
4. **Brand Voice:** Collect 3 tone adjectives, forbidden phrases, and brand hex colors / fonts.
5. **First 2 Controllers to Enable:** Choose from `email_lead_ingestion.py`, `weekly_market_post.py`, or a custom scheduled workflow.
6. **Write Files:** Populate `AGENTS.md` and `.agents/skills/brand-voice/SKILL.md`, then run one `DRY_RUN=True` controller test and verify the generated receipt.
