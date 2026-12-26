"""Tests for the coffee note entry. Run: python3 main.test.py"""

import pathlib

from main import NOTE


def test_length() -> None:
    assert 135 <= len(NOTE) <= 165, len(NOTE)
    assert len(NOTE) <= 180


def test_content() -> None:
    lowered = NOTE.lower()
    assert "two whole drops" in lowered
    assert "coffee" in lowered
    assert "thank you" in lowered
    assert "brew a fresh pot" in lowered


def test_family_friendly() -> None:
    banned = ["damn", "hell", "stupid", "idiot", "hate"]
    lowered = NOTE.lower()
    assert not any(word in lowered for word in banned)


def test_output_path_only() -> None:
    source = pathlib.Path(__file__).with_name("main.py").read_text(encoding="utf-8")
    assert "/output/entry.txt" in source
    assert "__file__" not in source


if __name__ == "__main__":
    test_length()
    test_content()
    test_family_friendly()
    test_output_path_only()
    print(f"All tests passed. NOTE is {len(NOTE)} characters.")
