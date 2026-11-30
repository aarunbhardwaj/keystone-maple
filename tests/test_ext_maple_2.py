from handoff.ext_maple_2 import normalize_summary


def test_ext_maple_2_normalizes() -> None:
    assert normalize_summary("  shift   ended ") == "shift  ended"
