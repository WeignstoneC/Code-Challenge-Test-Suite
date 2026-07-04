import pytest

from lib.palindrome import longest_palindromic_substring


@pytest.mark.parametrize(
    "s, expected",
    [
        ("babad", "bab"),
        ("cbbd", "bb"),
        ("a", "a"),
        ("ac", "a"),
        ("racecar", "racecar"),
        ("abcda", "a"),
        ("abacdfgdcaba", "aba"),
        ("aaaa", "aaaa"),
        ("abccccdd", "cccc"),
        ("forgeeksskeegfor", "geeksskeeg"),
    ],
)
def test_longest_palindromic_substring_basic_cases(s, expected):
    assert longest_palindromic_substring(s) == expected


def test_empty_string_returns_empty_string():
    assert longest_palindromic_substring("") == ""


def test_single_character_string():
    assert longest_palindromic_substring("z") == "z"


def test_all_same_characters():
    assert longest_palindromic_substring("bbbbbb") == "bbbbbb"


def test_mixed_with_numbers_and_letters():
    assert longest_palindromic_substring("a1b22b1a") == "a1b22b1a"


def test_no_palindrome_longer_than_one_character():
    assert longest_palindromic_substring("abcdef") == "a"
