import pytest

from mealie.services.parser_services.brute.process import parse, parse_fraction


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("½", 1 / 2),
        ("⅓", 1 / 3),
        ("⅔", 2 / 3),
        ("¼", 1 / 4),
        ("¾", 3 / 4),
        ("⅕", 1 / 5),
        ("⅖", 2 / 5),
        ("⅗", 3 / 5),
        ("⅘", 4 / 5),
        ("⅙", 1 / 6),
        ("⅚", 5 / 6),
        ("⅐", 1 / 7),
        ("⅛", 1 / 8),
        ("⅜", 3 / 8),
        ("⅝", 5 / 8),
        ("⅞", 7 / 8),
        ("⅑", 1 / 9),
        ("⅒", 1 / 10),
        ("1/2", 1 / 2),
        ("1/10", 1 / 10),
    ],
)
def test_parse_fraction(raw: str, expected: float):
    assert parse_fraction(raw) == expected


def test_one_tenth_cup():
    parsed = parse("⅒ cup flour", None)
    assert parsed.amount == 0.1
    assert parsed.unit == "cup"
    assert parsed.food == "flour"


def test_mixed_one_tenth():
    parsed = parse("1 ⅒ cups flour", None)
    assert parsed.amount == 1.1
    assert parsed.unit == "cups"
    assert parsed.food == "flour"
