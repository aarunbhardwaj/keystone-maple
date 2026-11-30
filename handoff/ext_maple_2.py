"""Helper for export (AC-HANDOFF-EXPORT-1)."""


def normalize_summary(text: str) -> str:
    """Collapse whitespace so equal summaries compare equal (AC-HANDOFF-EXPORT-1)."""
    return " ".join(text.split())
