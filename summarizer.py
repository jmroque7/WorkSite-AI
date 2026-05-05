"""Daily summary helpers for SiteBrief AI."""

from __future__ import annotations


def summarize_day(
    group_id: str,
    selected_date: str,
    manager_language: str,
) -> dict[str, list[str]]:
    """Create a daily manager summary for a Telegram group."""
    return {
        "progress": [
            "Concrete work completed on Level 2",
            "Electrical inspection finished in Zone B",
        ],
        "blockers": [
            "Three open blockers require follow-up",
            "Material delivery timing needs confirmation",
        ],
        "safety_concerns": [
            "One safety alert requires manager review",
        ],
        "material_requests": [
            "Confirm cable tray delivery for electrical team",
        ],
        "key_decisions": [
            f"Prepare the {manager_language} manager brief for group {group_id}",
        ],
        "action_items": [
            f"Review unresolved blockers from {selected_date}",
            "Assign a supervisor to close the safety alert",
        ],
    }
