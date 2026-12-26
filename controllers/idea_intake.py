"""
idea_intake.py (v1.1)
Deterministic Morning Idea-to-Task & Draft Controller.

Takes 1 or more raw ideas (from CLI or JSON), compiles active rules from
`rules/active_rules.json` (synced from Notion 01 · Rules & Playbook),
builds standardized Master Task payloads (defaulting `Today = False` so your
daily board never floods), runs code-level Hard Gate checks, saves Markdown
drafts stamped with a Rule Manifest, and writes an auditable JSON receipt.

Usage:
    python controllers/idea_intake.py
    python controllers/idea_intake.py --input sandbox-seed/sample_ideas.json
    python controllers/idea_intake.py --idea "How I use Notion rules" --type "Social Post" --today
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from base_controller import BaseController, ROOT_DIR
from rule_engine import (
    build_rule_manifest,
    format_manifest_markdown,
    lint_content_and_task,
    load_rules_bundle,
)

DRAFTS_DIR = ROOT_DIR / "drafts"
DEFAULT_SEED = ROOT_DIR / "sandbox-seed" / "sample_ideas.json"

TYPE_TO_TASK_TYPE = {
    "Social Post": "Content",
    "Blog / Essay": "Content",
    "Video / Short": "Content",
    "Product / Feature": "Build",
    "Other": "Ops",
}


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return slug[:48] or "idea"


class IdeaIntakeController(BaseController):
    name = "idea_intake"
    dry_run = True  # Never auto-publish; always stage in In Review

    def process_ideas(
        self,
        ideas: list[dict[str, Any]],
        default_today: bool = False,
    ) -> dict[str, Any]:
        active_rules, rules_meta = load_rules_bundle(scopes=["Content", "Tasks"])
        manifest = build_rule_manifest(active_rules, rules_meta)

        DRAFTS_DIR.mkdir(parents=True, exist_ok=True)
        date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

        standardized_tasks: list[dict[str, Any]] = []
        all_gates_passed = True

        for raw in ideas:
            title = str(raw.get("idea", "")).strip()
            idea_type = str(raw.get("type", "Social Post")).strip() or "Social Post"
            notes = str(raw.get("notes", "")).strip()
            is_today = bool(raw.get("today", default_today))
            if not title:
                continue

            task_type = TYPE_TO_TASK_TYPE.get(idea_type, "Content")
            safe_status = "In Review"  # Enforced by R-01 Human-in-the-Loop Safety Gate
            draft_slug = slugify(title)
            draft_path = DRAFTS_DIR / f"{date_str}-{draft_slug}.md"

            # Draft scaffold (your LLM fills in the substantive draft, then lints it with rule_engine.py --lint)
            body = (
                f"# {title}\n\n"
                f"- **Type:** {idea_type}\n"
                f"- **Status:** {safe_status}\n"
                f"- **Scheduled For Today:** {'Yes' if is_today else 'No (Backlog / Ready Queue)'}\n"
                f"- **Source Notes:** {notes or 'None provided yet.'}\n\n"
                "## Core Angle\n"
                f"Explain the real problem behind '{title}', the exact setup/plumbing used, and the concrete result.\n\n"
                "## Next Actions Checklist\n"
                "- [ ] Have your AI agent write the finished draft above using active Playbook guidelines\n"
                f"- [ ] Run `python controllers/rule_engine.py --lint {draft_path.relative_to(ROOT_DIR)}` to verify Hard Gates\n"
                "- [ ] Approve in Notion 03 · Master Tasks before publishing\n"
            )

            lint = lint_content_and_task(
                text=f"{title}\n{notes}\n{body}",
                task_status=safe_status,
                rules=active_rules,
            )
            if not lint.passed:
                all_gates_passed = False

            manifest_block = format_manifest_markdown(manifest, lint)
            draft_path.write_text(f"{manifest_block}\n\n{body}", encoding="utf-8")

            # Standardized Notion 03 · Master Tasks card payload
            task_card = {
                "Task": f"[{idea_type}] {title}",
                "Status": safe_status if lint.passed else "Blocked",
                "Mode": "Co-Pilot",
                "Type": task_type,
                "Rules Applied": manifest["summary"],
                "Output": str(draft_path.relative_to(ROOT_DIR)),
                "Blocker": ""
                if lint.passed
                else "; ".join(f"[{v.rule_id}] {v.message}" for v in lint.violations),
                "Today": is_today,
                "HardGatesPassed": lint.passed,
                "LintDetails": lint.to_dict(),
            }
            standardized_tasks.append(task_card)

        summary = (
            f"Processed {len(standardized_tasks)} idea(s) under {manifest['rule_count']} active rule(s). "
            f"Hard gates passed: {all_gates_passed}."
        )
        receipt_path = self.write_receipt(
            status="In Review" if all_gates_passed else "Blocked",
            summary=summary,
            payload={
                "rule_manifest": manifest,
                "hard_gates_passed": all_gates_passed,
                "tasks": standardized_tasks,
            },
        )
        return {
            "summary": summary,
            "hard_gates_passed": all_gates_passed,
            "rule_manifest": manifest,
            "tasks": standardized_tasks,
            "receipt_path": str(receipt_path),
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run deterministic Morning Idea Intake.")
    parser.add_argument("--input", type=Path, default=None, help="Path to JSON array of ideas.")
    parser.add_argument("--idea", type=str, default=None, help="Single raw idea title.")
    parser.add_argument("--type", type=str, default="Social Post", help="Idea type.")
    parser.add_argument("--notes", type=str, default="", help="Optional context notes.")
    parser.add_argument(
        "--today",
        action="store_true",
        help="Flag processed task(s) for Today (defaults to False so your daily board never floods).",
    )
    args = parser.parse_args()

    if args.idea:
        ideas: list[dict[str, Any]] = [
            {"idea": args.idea, "type": args.type, "notes": args.notes, "today": args.today}
        ]
    else:
        source_path = args.input or DEFAULT_SEED
        ideas = json.loads(source_path.read_text(encoding="utf-8"))

    controller = IdeaIntakeController()
    result = controller.process_ideas(ideas, default_today=args.today)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
