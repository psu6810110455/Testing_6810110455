import unittest
from coe_number.funny_string import funny_string

class FunnyStringTest(unittest.TestCase):
    def test_give_acxz_is_funny(self):
        s = "acxz"
        result = funny_string(s)
        self.assertEqual(result, "Funny")

    def test_give_bcxz_is_not_funny(self):
        s = "bcxz"
        result = funny_string(s)
        self.assertEqual(result, "Not Funny")

    def test_give_ivvkxq_is_not_funny(self):
        s = "ivvkxq"
        result = funny_string(s)
        self.assertEqual(result, "Not Funny")

    def test_give_ivvkx_is_not_funny(self):
        s = "ivvkx"
        result = funny_string(s)
        self.assertEqual(result, "Not Funny")

    def test_give_empty_string(self):
        # Additional edge case for coverage/robustness
        s = ""
        result = funny_string(s)
        self.assertEqual(result, "Funny") # range(1, 0) is empty, diffs are equal []
