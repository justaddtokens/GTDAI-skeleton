"""
email_lead_ingestion.py
Deterministic starter controller for sandbox/client demos:
1. Reads inbound lead emails (from sandbox-seed/mock_emails.json in dry-run mode)
2. Validates required intake fields (name, address/location, timeline, scope)
3. Loads persistent rules from AGENTS.md + skills
4. Prepares a clean structured handoff bundle for the Lead Agent -> Follow-Up Subagent
5. Parks result in Status = "In Review" (never auto-sends emails)
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from base_controller import BaseController, ROOT_DIR

REQUIRED_FIELDS = ("sender_name", "location", "service_requested", "timeline")


class EmailLeadIngestionController(BaseController):
    name = "email_lead_ingestion"
    dry_run = True

    def fetch_inbound_emails(self) -> list[dict[str, Any]]:
        seed_path = ROOT_DIR / "sandbox-seed" / "mock_emails.json"
        return json.loads(seed_path.read_text(encoding="utf-8"))

    def validate_lead(self, email: dict[str, Any]) -> list[str]:
        return [field for field in REQUIRED_FIELDS if not email.get(field)]

    def run(self) -> Path:
        rules = self.load_rules()
        emails = self.fetch_inbound_emails()

        processed: list[dict[str, Any]] = []
        for item in emails:
            missing = self.validate_lead(item)
            processed.append(
                {
                    "email_id": item["id"],
                    "from": item.get("sender_name"),
                    "subject": item.get("subject"),
                    "missing_required_fields": missing,
                    "ready_for_quote": len(missing) == 0,
                    "recommended_action": (
                        "Draft quote + follow-up using AGENTS.md pricing floor"
                        if not missing
                        else f"Draft polite reply requesting missing fields: {', '.join(missing)}"
                    ),
                    "target_notion_status": "In Review",
                }
            )

        receipt = self.write_receipt(
            status="In Review",
            summary=f"Ingested {len(processed)} mock inbound lead(s) with {len(rules)} rule source(s) loaded.",
            payload={"rules_loaded": list(rules.keys()), "leads": processed},
        )
        print(f"[OK] {self.name} completed (DRY_RUN={self.dry_run}). Receipt: {receipt}")
        return receipt


if __name__ == "__main__":
    EmailLeadIngestionController().run()
