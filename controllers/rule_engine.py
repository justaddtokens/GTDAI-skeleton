"""
rule_engine.py
Deterministic rule loader, Rule Manifest builder, and code-level Hard Gate linter.

Separates probabilistic LLM creativity from deterministic enforcement:
- Loads active rules from `rules/active_rules.json` (synced from Notion 01 · Rules & Playbook).
- Filters rules by scope (`Global` + requested scopes).
- Builds a visible Rule Manifest so users always know which rules governed a run.
- Enforces Hard Gates in Python (em dashes, banned hype words, required status/fields).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_RULES_PATH = ROOT_DIR / "rules" / "active_rules.json"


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


def load_active_rules(
    scopes: list[str] | None = None,
    rules_path: Path = DEFAULT_RULES_PATH,
) -> list[dict[str, Any]]:
    """Return active rules matching 'Global' plus any requested scopes."""
    if not rules_path.exists():
        raise FileNotFoundError(
            f"Rules file not found at {rules_path}. Sync from Notion 01 · Rules & Playbook first."
        )
    data = json.loads(rules_path.read_text(encoding="utf-8"))
    allowed = {"Global"}
    if scopes:
        allowed.update(scopes)

    return [
        rule
        for rule in data.get("rules", [])
        if rule.get("active", False) and rule.get("scope") in allowed
    ]


def build_rule_manifest(rules: list[dict[str, Any]]) -> dict[str, Any]:
    """Create a human- and machine-readable manifest proving which rules were loaded."""
    summary_tokens = [f"{r['id']} ({r['scope']} · {r['enforcement']})" for r in rules]
    return {
        "rule_count": len(rules),
        "rule_ids": [r["id"] for r in rules],
        "summary": ", ".join(summary_tokens) if summary_tokens else "None",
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
    """Deterministically enforce all active Hard Gate checks in Python."""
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
                        message=f"Found banned hype phrase: '{phrase}'.",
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
    lines = [
        "> **Rule Manifest (Verified Plumbing Receipt)**",
        f"> - **Rules Loaded ({manifest['rule_count']}):** {manifest['summary']}",
        f"> - **Code-Level Hard Gates:** `{gate_badge}`",
    ]
    if not lint_result.passed:
        for v in lint_result.violations:
            lines.append(f"> - **Violation [{v.rule_id}]:** {v.message}")
    return "\n".join(lines)
