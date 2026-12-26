"""
weekly_market_post.py
Deterministic starter controller for a weekly scheduled X post
(e.g. Oakland, CA real estate market update):
1. Fetches structured market stats (mock/API hook)
2. Loads persistent AGENTS.md + Brand Voice rules
3. Runs deterministic post-checks (<= 280 chars, 0 em dashes, source date cited)
4. Saves draft + audit receipt in Status = "In Review" (never auto-posts)
"""

from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Any

from base_controller import BaseController


class WeeklyMarketPostController(BaseController):
    name = "weekly_market_post"
    dry_run = True

    def fetch_market_stats(self, city: str) -> dict[str, Any]:
        # Replace with live Redfin / MLS / web-search API connector in production
        return {
            "city": city,
            "as_of": date.today().isoformat(),
            "median_sale_price": "$845,000",
            "yoy_change": "+3.2%",
            "median_days_on_market": 24,
            "active_inventory_yoy": "+11%",
            "source": "Redfin Data Center",
        }

    def validate_x_post(self, draft: str, as_of: str) -> dict[str, bool]:
        return {
            "under_280_chars": len(draft) <= 280,
            "zero_em_dashes": "\u2014" not in draft,
            "date_cited": as_of in draft,
        }

    def run(self, city: str = "Oakland, CA") -> Path:
        rules = self.load_rules()
        stats = self.fetch_market_stats(city)

        # In live mode, the Copy Subagent generates this from `stats` + `rules`
        sample_draft = (
            f"{stats['city']} real estate snapshot ({stats['as_of']}): "
            f"Median sale price sits at {stats['median_sale_price']} ({stats['yoy_change']} YoY) "
            f"with {stats['median_days_on_market']} median days on market and {stats['active_inventory_yoy']} more inventory. "
            f"Source: {stats['source']}."
        )

        checks = self.validate_x_post(sample_draft, stats["as_of"])
        all_passed = all(checks.values())

        receipt = self.write_receipt(
            status="In Review" if all_passed else "Blocked",
            summary=f"Prepared weekly X post for {city} ({len(sample_draft)} chars). Checks passed: {all_passed}.",
            payload={
                "rules_loaded": list(rules.keys()),
                "stats": stats,
                "draft_text": sample_draft,
                "deterministic_checks": checks,
            },
        )
        print(f"[OK] {self.name} completed (DRY_RUN={self.dry_run}). Receipt: {receipt}")
        return receipt


if __name__ == "__main__":
    WeeklyMarketPostController().run()
