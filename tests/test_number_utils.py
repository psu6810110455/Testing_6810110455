from coe_number.number_utils import is_prime_list
import unittest


class PrimeListTest(unittest.TestCase):
    def test_give_2_3_is_prime(self):
        prime_list = [2, 3]
        is_prime = is_prime_list(prime_list)
        self.assertTrue(is_prime)

    def test_give_prime_list_return_true(self):
        prime_list = [5, 7, 11, 13]
        is_prime = is_prime_list(prime_list)
        self.assertTrue(is_prime)

    def test_give_even_list_return_false(self):
        prime_list = [4, 6, 8, 10]
        is_prime = is_prime_list(prime_list)
        self.assertFalse(is_prime)

    def test_give_composite_list_return_false(self):
        prime_list = [9, 15, 21, 25]
        is_prime = is_prime_list(prime_list)
        self.assertFalse(is_prime)

    def test_give_mix_list_return_false(self):
        prime_list = [2, 3, 4, 5]
        is_prime = is_prime_list(prime_list)
        self.assertFalse(is_prime)

    def test_give_negative_list_return_false(self):
        prime_list = [-1, -2, -3]
        is_prime = is_prime_list(prime_list)
        self.assertFalse(is_prime)

    def test_give_zero_list_return_false(self):
        prime_list = [0]
        is_prime = is_prime_list(prime_list)
        self.assertFalse(is_prime)

    def test_give_empty_list_return_true(self):
        prime_list = []
        is_prime = is_prime_list(prime_list)
        self.assertTrue(is_prime)
