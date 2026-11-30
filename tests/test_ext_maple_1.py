from handoff.ext_maple_1 import normalize_summary


def test_ext_maple_1_normalizes() -> None:
    assert normalize_summary("  shift   ended ") == "shift  ended"
