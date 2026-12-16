"""Checks for the Kitchen Perfumery entry text (RULES gate + brief)."""

from main import ENTRY

NOTES = ["lemon", "grapefruit", "mint", "ginger",
         "cedarwood", "sandalwood", "incense"]


def test_length_gate():
    # Sealed scorer: UTF-8 text of 1 to 800 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 800
    assert ENTRY.strip()


def test_all_public_notes_present():
    text = ENTRY.lower()
    for note in NOTES:
        assert note in text, note


def test_gram_arithmetic():
    top = 1.2 + 0.3
    heart = 1.0 + 0.5
    base = 1.4 + 1.1 + 0.5
    oils = top + heart + base
    assert abs(oils - 6.0) < 1e-9
    assert abs(oils + 24.0 - 30.0) < 1e-9
    assert abs(top / oils - 0.25) < 1e-9
    assert abs(heart / oils - 0.25) < 1e-9
    assert abs(base / oils - 0.50) < 1e-9


def test_steps_and_safety():
    text = ENTRY.lower()
    assert "macerate 14 days" in text
    assert "dark cupboard" in text
    # Ends with the one patch-test safety note.
    last = ENTRY.strip().splitlines()[-1].lower()
    assert last.startswith("patch test")
    assert "inner elbow" in last and "24 hours" in last


def test_no_original_formula_claim():
    assert "not the original formula" in ENTRY.lower()
