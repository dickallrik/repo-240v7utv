"""Tests for the strings module."""

import pytest

from src.textutils.strings import (
    capitalize_words,
    count_consonants,
    count_vowels,
    is_palindrome,
    remove_duplicates,
    reverse,
    truncate,
)


class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"


class TestIsPalindrome:
    def test_true(self):
        assert is_palindrome("racecar") is True

    def test_false(self):
        assert is_palindrome("hello") is False

    def test_with_spaces(self):
        assert is_palindrome("nurses run") is True

    def test_case_insensitive(self):
        assert is_palindrome("Madam") is True

    def test_empty(self):
        assert is_palindrome("") is True


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("python") == "Python"

    def test_empty(self):
        assert capitalize_words("") == ""


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("gym") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_case_insensitive(self):
        assert count_vowels("AEIOU") == 5


class TestCountConsonants:
    def test_basic(self):
        assert count_consonants("hello") == 3

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_with_numbers(self):
        assert count_consonants("h3llo") == 3


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_very_short_max(self):
        assert truncate("hello", 2) == "he"

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            truncate("hello", -1)

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="~") == "hello w~"


class TestRemoveDuplicates:
    def test_basic(self):
        assert remove_duplicates("aabbcc") == "abc"

    def test_no_duplicates(self):
        assert remove_duplicates("abc") == "abc"

    def test_preserves_order(self):
        assert remove_duplicates("banana") == "ban"

    def test_empty(self):
        assert remove_duplicates("") == ""
