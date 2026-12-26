"""
rule_engine.py (v1.1)
Deterministic rule loader, Rule Manifest builder, staleness checker, and code-level Hard Gate linter.

Supports BOTH:
1. Library usage from controllers (e.g., idea_intake.py).
2. Direct CLI linting of any finished LLM-written draft before moving a task to In Review:
       python controllers/rule_engine.py --lint drafts/my-post.md --status "In Review"
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_RULES_PATH = ROOT_DIR / "rules" / "active_rules.json"
STALE_AFTER_HOURS = 48


@dataclass
class GateViolation:
    rule_id: str
    rule_name: str
    message: str


@dataclass
class LintResult:
    passed: bool
    violations: list[GateViolation] = field(default_factory=list)
    rules_checked: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "passed": self.passed,
            "rules_checked": self.rules_checked,
            "violations": [
                {
                    "rule_id": v.rule_id,
                    "rule_name": v.rule_name,
                    "message": v.message,
                }
                for v in self.violations
            ],
        }


def load_rules_bundle(
    scopes: list[str] | None = None,
    rules_path: Path = DEFAULT_RULES_PATH,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Return (active_rules, metadata) including sync staleness status."""
    if not rules_path.exists():
        raise FileNotFoundError(
            f"Rules file not found at {rules_path}. Sync from Notion 01 · Rules & Playbook first."
        )
    data = json.loads(rules_path.read_text(encoding="utf-8"))
    allowed = {"Global"}
    if scopes:
        allowed.update(scopes)

    active = [
        rule
        for rule in data.get("rules", [])
        if rule.get("active", False) and rule.get("scope") in allowed
    ]

    synced_at = data.get("synced_at", "")
    is_stale = False
    stale_note = "Fresh"
    if not synced_at:
        is_stale = True
        stale_note = "Missing synced_at timestamp - ask your LLM to sync from Notion 01 · Rules & Playbook."
    else:
        try:
            synced_dt = datetime.fromisoformat(synced_at.replace("Z", "+00:00"))
            age_hours = (datetime.now(timezone.utc) - synced_dt).total_seconds() / 3600.0
            if age_hours > STALE_AFTER_HOURS:
                is_stale = True
                stale_note = (
                    f"Rules cache is {int(age_hours)}h old (>{STALE_AFTER_HOURS}h) - "
                    "ask your LLM to sync from Notion 01 · Rules & Playbook."
                )
        except ValueError:
            is_stale = True
            stale_note = "Invalid synced_at format - re-sync rules from Notion."

    meta = {
        "source": data.get("source", "unknown"),
        "synced_at": synced_at or "Not recorded",
        "is_stale": is_stale,
        "sync_status": stale_note,
    }
    return active, meta


def load_active_rules(
    scopes: list[str] | None = None,
    rules_path: Path = DEFAULT_RULES_PATH,
) -> list[dict[str, Any]]:
    """Backwards-compatible helper returning only the filtered active rules list."""
    rules, _ = load_rules_bundle(scopes=scopes, rules_path=rules_path)
    return rules


def build_rule_manifest(
    rules: list[dict[str, Any]],
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a human- and machine-readable manifest proving which rules were loaded."""
    summary_tokens = [f"{r['id']} ({r['scope']} · {r['enforcement']})" for r in rules]
    meta = meta or {"synced_at": "Not recorded", "is_stale": False, "sync_status": "Unknown"}
    return {
        "rule_count": len(rules),
        "rule_ids": [r["id"] for r in rules],
        "summary": ", ".join(summary_tokens) if summary_tokens else "None",
        "synced_at": meta.get("synced_at", "Not recorded"),
        "is_stale": meta.get("is_stale", False),
        "sync_status": meta.get("sync_status", "Unknown"),
        "rules": [
            {
                "id": r["id"],
                "name": r["name"],
                "scope": r["scope"],
                "enforcement": r["enforcement"],
            }
            for r in rules
        ],
    }


def lint_content_and_task(
    text: str,
    task_status: str,
    rules: list[dict[str, Any]],
) -> LintResult:
    """Deterministically enforce all active data-driven Hard Gate checks in Python."""
    violations: list[GateViolation] = []
    checked: list[str] = []

    for rule in rules:
        if rule.get("enforcement") != "Hard Gate":
            continue
        rule_id = rule["id"]
        rule_name = rule["name"]
        checked.append(rule_id)
        checks = rule.get("checks", {})

        # Gate 1: Required human-in-the-loop task status
        req_status = checks.get("required_status")
        if req_status and task_status != req_status:
            violations.append(
                GateViolation(
                    rule_id=rule_id,
                    rule_name=rule_name,
                    message=f"Task status '{task_status}' violates required safe status '{req_status}'.",
                )
            )

        # Gate 2: Zero em dashes
        if checks.get("forbid_em_dash") and "\u2014" in text:
            count = text.count("\u2014")
            violations.append(
                GateViolation(
                    rule_id=rule_id,
                    rule_name=rule_name,
                    message=f"Found {count} forbidden em dash character(s).",
                )
            )

        # Gate 3: Banned hype / clickbait phrases
        for phrase in checks.get("banned_phrases", []):
            if re.search(rf"\b{re.escape(phrase)}\b", text, flags=re.IGNORECASE):
                violations.append(
                    GateViolation(
                        rule_id=rule_id,
                        rule_name=rule_name,
                        message=f"Found banned phrase: '{phrase}'.",
                    )
                )

        # Gate 4: Optional max character limit (e.g., X posts or bios)
        max_chars = checks.get("max_chars")
        if isinstance(max_chars, int) and len(text.strip()) > max_chars:
            violations.append(
                GateViolation(
                    rule_id=rule_id,
                    rule_name=rule_name,
                    message=f"Draft length ({len(text.strip())} chars) exceeds max_chars ({max_chars}).",
                )
            )

        # Gate 5: Optional forbidden regex patterns (e.g., unverified pricing or guarantees)
        for pattern in checks.get("forbid_regex", []):
            match = re.search(pattern, text, flags=re.IGNORECASE)
            if match:
                violations.append(
                    GateViolation(
                        rule_id=rule_id,
                        rule_name=rule_name,
                        message=f"Matched forbidden pattern '{pattern}' ('{match.group(0)}').",
                    )
                )

        # Gate 6: Optional required section headings
        for heading in checks.get("required_sections", []):
            if heading.lower() not in text.lower():
                violations.append(
                    GateViolation(
                        rule_id=rule_id,
                        rule_name=rule_name,
                        message=f"Missing required section: '{heading}'.",
                    )
                )

    return LintResult(
        passed=len(violations) == 0,
        violations=violations,
        rules_checked=checked,
    )


def format_manifest_markdown(manifest: dict[str, Any], lint_result: LintResult) -> str:
    """Render a clean Rule Manifest header to stamp onto every generated draft."""
    gate_badge = "PASS" if lint_result.passed else f"FAIL ({len(lint_result.violations)} issue(s))"
    sync_line = f"`{manifest['synced_at']}`"
    if manifest.get("is_stale"):
        sync_line += f" (WARNING: {manifest['sync_status']})"

    lines = [
        "> **Rule Manifest (Verified Plumbing Receipt)**",
        f"> - **Rules Loaded ({manifest['rule_count']}):** {manifest['summary']}",
        f"> - **Rules Synced At:** {sync_line}",
        f"> - **Code-Level Hard Gates:** `{gate_badge}`",
    ]
    if not lint_result.passed:
        for v in lint_result.violations:
            lines.append(f"> - **Violation [{v.rule_id}]:** {v.message}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Lint any finished draft against active Hard Gates.")
    parser.add_argument("--lint", type=Path, required=True, help="Path to Markdown/text draft to verify.")
    parser.add_argument("--status", type=str, default="In Review", help="Target Notion task status.")
    parser.add_argument(
        "--scopes",
        nargs="*",
        default=["Content", "Tasks"],
        help="Additional rule scopes beyond Global.",
    )
    args = parser.parse_args()

    draft_text = args.lint.read_text(encoding="utf-8")
    rules, meta = load_rules_bundle(scopes=args.scopes)
    manifest = build_rule_manifest(rules, meta)
    result = lint_content_and_task(text=draft_text, task_status=args.status, rules=rules)

    print(
        json.dumps(
            {
                "file": str(args.lint),
                "rule_manifest": manifest,
                "lint": result.to_dict(),
            },
            indent=2,
        )
    )
    raise SystemExit(0 if result.passed else 1)


if __name__ == "__main__":
    main()
