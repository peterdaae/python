import unittest

from lecture_01.conversions import age_from_birth_year, kg_to_pounds
from lecture_02.conditionals import actual_floor, describe_status
from lecture_02.letter_grade import letter_grade
from lecture_02.number_stats import summarize
from lecture_03.caesar_cipher import decode, encode
from lecture_03.calculator import calculate
from lecture_03.largest_digit import largest_digit
from lecture_03.math_functions import factorial
from lecture_03.palindrome import is_palindrome
from lecture_03.prime_checker import is_prime
from lecture_04.list_operations import remove_middle, rotate_right, swap_first_last, zero_even
from lecture_04.merge_unique import merge_unique
from lecture_04.random_lists import remove_duplicates, remove_odd, sum_without_smallest
from lecture_05.anagram import is_anagram
from lecture_05.reverse_lookup import reverse_lookup
from lecture_05.scrabble_score import scrabble_score
from lecture_06.csv_cleaner import validate_row
from lecture_06.log_summary import summarize_log


class Lecture01Tests(unittest.TestCase):
    def test_conversions(self):
        self.assertAlmostEqual(kg_to_pounds(10), 22.0462)
        self.assertEqual(age_from_birth_year(2000, current_year=2026), 26)


class Lecture02Tests(unittest.TestCase):
    def test_floor_skips_thirteen(self):
        self.assertEqual(actual_floor(12), 12)
        self.assertEqual(actual_floor(20), 19)

    def test_status(self):
        self.assertEqual(describe_status(404), "Client error")
        self.assertEqual(describe_status(302), "Unknown status")

    def test_letter_grade(self):
        self.assertEqual(letter_grade(100), "A")
        self.assertEqual(letter_grade(85), "B")
        self.assertEqual(letter_grade(1), "F")
        with self.assertRaises(ValueError):
            letter_grade(101)

    def test_range_is_positive(self):
        self.assertEqual(summarize([3, 3, 9])["range"], 6)
        self.assertEqual(summarize([3, 3, 9])["average"], 5)


class Lecture03Tests(unittest.TestCase):
    def test_caesar_round_trip(self):
        self.assertEqual(encode("Hello, World!"), "Khoor, Zruog!")
        self.assertEqual(decode("Khoor, Zruog!"), "Hello, World!")
        self.assertEqual(encode("xyz"), "abc")

    def test_calculator(self):
        self.assertEqual(calculate(6, "*", 7), 42)
        self.assertEqual(calculate(7, "/", 2), 3.5)
        with self.assertRaises(ZeroDivisionError):
            calculate(1, "/", 0)
        with self.assertRaises(ValueError):
            calculate(1, "%", 2)

    def test_math(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(5), 120)
        self.assertEqual(largest_digit(3901827), 9)

    def test_palindrome(self):
        self.assertTrue(is_palindrome("tacocat"))
        self.assertTrue(is_palindrome("Was it a car or a cat I saw?"))
        self.assertFalse(is_palindrome("python"))

    def test_prime(self):
        primes = [n for n in range(30) if is_prime(n)]
        self.assertEqual(primes, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])


class Lecture04Tests(unittest.TestCase):
    def test_list_operations(self):
        values = [1, 2, 3, 4, 5]
        self.assertEqual(swap_first_last(values), [5, 2, 3, 4, 1])
        self.assertEqual(rotate_right(values), [5, 1, 2, 3, 4])
        self.assertEqual(zero_even(values), [1, 0, 3, 0, 5])
        self.assertEqual(remove_middle(values), [1, 2, 4, 5])
        self.assertEqual(values, [1, 2, 3, 4, 5])

    def test_unique(self):
        self.assertEqual(merge_unique([1, 2, 3], [3, 4]), [1, 2, 3, 4])
        self.assertEqual(remove_duplicates([(1, 2), (3, 4), (1, 2)]), [(1, 2), (3, 4)])

    def test_random_list_helpers(self):
        self.assertEqual(remove_odd([1, 2, 3, 4]), [2, 4])
        self.assertEqual(sum_without_smallest([5, 1, 3]), 8)


class Lecture05Tests(unittest.TestCase):
    def test_anagram(self):
        self.assertTrue(is_anagram("listen", "silent"))
        self.assertFalse(is_anagram("aab", "abb"))

    def test_lookup_and_scrabble(self):
        self.assertEqual(reverse_lookup({"a": 1, "b": 2, "c": 1}, 1), ["a", "c"])
        self.assertEqual(scrabble_score("python"), 14)
        self.assertEqual(scrabble_score("Python"), 14)


class Lecture06Tests(unittest.TestCase):
    def test_log_summary(self):
        counts, bad = summarize_log(["2026-01-01 INFO ok", "", "garbage", "2026-01-02 error boom"])
        self.assertEqual(counts["INFO"], 1)
        self.assertEqual(counts["ERROR"], 1)
        self.assertEqual(bad, 1)

    def test_validate_row(self):
        self.assertIsNone(validate_row(["1", "Alice", "21", "a@email.com"]))
        self.assertEqual(validate_row(["2", "Bob", "", "b@email.com"]), 'invalid age ""')
        self.assertEqual(validate_row(["4", "Dina", "17", "d@email.com"]), "underage (17)")


if __name__ == "__main__":
    unittest.main()
