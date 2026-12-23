import unittest

import pytest

from lab4 import (
    compress_string,
    count_vowels,
    divide_elements,
    find_common_elements,
    flatten_list,
    group_by_length,
    is_pangram,
    is_prime,
    is_strong_password,
    word_frequency,
)


class TestLab4(unittest.TestCase):
    __test__ = False

    def test_1_count_vowels(self):
        self.assertEqual(count_vowels("Привет, World! 123"), 3)
        self.assertEqual(count_vowels(""), 0)
        self.assertEqual(count_vowels("bcd"), 0)

    def test_2_find_common_elements(self):
        self.assertEqual(find_common_elements([1, 2, 2, 3], [2, 3, 4]), [2, 3])
        self.assertEqual(find_common_elements([1], [2]), [])
        self.assertEqual(find_common_elements([], []), [])

    def test_3_is_prime(self):
        self.assertTrue(is_prime(17))
        self.assertTrue(is_prime(1000003))
        for number in (-5, 0, 1, 100):
            self.assertFalse(is_prime(number))

    def test_6_compress_string(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")
        self.assertEqual(compress_string("abc"), "abc")
        self.assertEqual(compress_string("a"), "a")
        self.assertEqual(compress_string(""), "")


def test_4_is_pangram():
    assert is_pangram("The quick brown fox jumps over the lazy dog!")
    assert not is_pangram("The quick brown fox jumps over the lay dog")
    assert not is_pangram("")
    assert not is_pangram("!@#$")


def test_5_group_by_length():
    assert group_by_length(["я", "он", "мы"]) == {1: ["я"], 2: ["он", "мы"]}
    assert group_by_length(["кот", "дом"]) == {3: ["кот", "дом"]}
    assert group_by_length([""]) == {0: [""]}
    assert group_by_length([]) == {}


def test_7_is_strong_password():
    assert is_strong_password("Str0ng!Pass")
    for password in ("S0!a", "password1!", "PASSWORD1!", "Password!", "Password1"):
        assert not is_strong_password(password)


def test_8_flatten_list():
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]
    assert flatten_list([1, 2]) == [1, 2]
    assert flatten_list([[], [[]]]) == []
    assert flatten_list([]) == []


@pytest.fixture
def sample_text():
    return "Cat, cat! Dog... CAT"


def test_9_word_frequency(sample_text):
    assert word_frequency(sample_text) == {"cat": 3, "dog": 1}
    assert word_frequency("") == {}


def test_10_divide_elements():
    assert divide_elements([10, -5, 2.5], 5) == [2, -1, 0.5]
    with pytest.raises(ValueError):
        divide_elements([1], 0)
