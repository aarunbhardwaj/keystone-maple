"""Helper for create (AC-HANDOFF-CREATE-1)."""


def normalize_summary(text: str) -> str:
    """Collapse whitespace so equal summaries compare equal (AC-HANDOFF-CREATE-1)."""
    return " ".join(text.split())
