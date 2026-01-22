import unittest
from problems import *


class TestProblems(unittest.TestCase):

    def test_numbers_up_to(self):
        self.assertEqual(numbers_up_to(5), [1, 2, 3, 4, 5])

    def test_reverse_list(self):
        self.assertEqual(reverse_list([1, 2, 3]), [3, 2, 1])

    def test_even_or_odd(self):
        self.assertEqual(even_or_odd(4), "Even")
        self.assertEqual(even_or_odd(7), "Odd")

    def test_sum_of_evens(self):
        self.assertEqual(sum_of_evens(10), 30)

    def test_count_vowels(self):
        self.assertEqual(count_vowels("hello"), 2)
        self.assertEqual(count_vowels("bcdf"), 0)

    def test_largest_number(self):
        self.assertEqual(largest_number([3, 9, 1]), 9)

    def test_remove_duplicates(self):
        self.assertEqual(remove_duplicates([1, 2, 2, 3, 1]), [1, 2, 3])

    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("level"))
        self.assertFalse(is_palindrome("hello"))

    def test_average(self):
        self.assertEqual(average([2, 4, 6]), 4)

    def test_find_missing_number(self):
        self.assertEqual(find_missing_number([1, 2, 4, 5]), 3)

    def test_fizz_buzz(self):
        self.assertEqual(
            fizz_buzz(5),
            [1, 2, "Fizz", 4, "Buzz"]
        )


if __name__ == "__main__":
    unittest.main()