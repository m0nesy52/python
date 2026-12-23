import string
import sys
import unittest
from pathlib import Path

import pytest


def count_vowels(text):
    return sum(char in "aeiouаеёиоуыэюя" for char in text.lower())


def find_common_elements(first, second):
    return list(dict.fromkeys(item for item in first if item in second))


def is_prime(number):
    return number > 1 and all(number % i for i in range(2, int(number ** 0.5) + 1))


def is_pangram(text):
    letters = set(text.lower())
    return set(string.ascii_lowercase) <= letters or set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя") <= letters


def group_by_length(words):
    groups = {}
    for word in words:
        groups.setdefault(len(word), []).append(word)
    return groups


def compress_string(text):
    result = ""
    count = 1
    for i in range(len(text)):
        if i + 1 < len(text) and text[i] == text[i + 1]:
            count += 1
        else:
            result += text[i] + str(count)
            count = 1
    return result if len(result) < len(text) else text


def is_strong_password(password):
    return (
        len(password) >= 8
        and any(char.isupper() for char in password)
        and any(char.islower() for char in password)
        and any(char.isdigit() for char in password)
        and any(char in string.punctuation for char in password)
    )


def flatten_list(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result += flatten_list(item)
        else:
            result.append(item)
    return result


def word_frequency(text):
    result = {}
    for word in text.lower().split():
        word = word.strip(string.punctuation)
        if word:
            result[word] = result.get(word, 0) + 1
    return result


def divide_elements(numbers, divisor):
    if divisor == 0:
        raise ValueError("На ноль делить нельзя")
    return [number / divisor for number in numbers]


def main():
    print("1. Гласных в слове «Привет»:", count_vowels("Привет"))
    print("2. Общие элементы [1, 2, 3] и [2, 3, 4]:", find_common_elements([1, 2, 3], [2, 3, 4]))
    print("3. Число 17 простое:", "да" if is_prime(17) else "нет")
    print("4. «Hello» — панграмма:", "да" if is_pangram("Hello") else "нет")
    print("5. Слова по длине:", group_by_length(["я", "он", "мы", "кот"]))
    print("6. Сжатие «aabcccccaaa»:", compress_string("aabcccccaaa"))
    print("7. Пароль «Str0ng!Pass» надежный:", "да" if is_strong_password("Str0ng!Pass") else "нет")
    print("8. Плоский список:", flatten_list([1, [2, [3, 4], 5], 6]))
    print("9. Частота слов «Cat cat dog»:", word_frequency("Cat cat dog"))
    print("10. Деление [10, 20] на 5:", divide_elements([10, 20], 5))

    print("\nТесты unittest (4):", flush=True)
    suite = unittest.defaultTestLoader.loadTestsFromName("test_lab4.TestLab4")
    unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)

    print("\nТесты pytest (6):", flush=True)
    pytest.main([str(Path(__file__).with_name("test_lab4.py")), "-v"])


if __name__ == "__main__":
    main()
