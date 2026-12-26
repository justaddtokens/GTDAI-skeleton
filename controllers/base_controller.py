"""
base_controller.py
Deterministic controller base class for loading persistent rules,
enforcing DRY_RUN safety locks, and writing auditable run receipts.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
RECEIPTS_DIR = ROOT_DIR / "receipts"


class BaseController:
    name: str = "base_controller"
    dry_run: bool = True  # Safety lock: never execute external side effects unattended

    def load_rules(self) -> dict[str, str]:
        """Load persistent markdown rules from AGENTS.md and enabled skills."""
        rules: dict[str, str] = {}
        agents_md = ROOT_DIR / "AGENTS.md"
        if agents_md.exists():
            rules["AGENTS.md"] = agents_md.read_text(encoding="utf-8")

        skills_dir = ROOT_DIR / ".agents" / "skills"
        if skills_dir.exists():
            for skill_file in sorted(skills_dir.glob("*/SKILL.md")):
                key = f"skill:{skill_file.parent.name}"
                rules[key] = skill_file.read_text(encoding="utf-8")
        return rules

    def write_receipt(self, status: str, summary: str, payload: dict[str, Any]) -> Path:
        """Persist a timestamped JSON receipt for Notion Run Log / auditing."""
        RECEIPTS_DIR.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        out_path = RECEIPTS_DIR / f"{stamp}_{self.name}.json"
        record = {
            "controller": self.name,
            "timestamp_utc": stamp,
            "dry_run": self.dry_run,
            "notion_status": status,
            "summary": summary,
            "payload": payload,
        }
        out_path.write_text(json.dumps(record, indent=2), encoding="utf-8")
        return out_path
