import unittest
from coe_number.alternating_characters import alternating_characters

class AlternatingCharactersTest(unittest.TestCase):
    def test_give_aaaa_return_3(self):
        s = "AAAA"
        result = alternating_characters(s)
        self.assertEqual(result, 3)

    def test_give_bbbbb_return_4(self):
        s = "BBBBB"
        result = alternating_characters(s)
        self.assertEqual(result, 4)

    def test_give_abababab_return_0(self):
        s = "ABABABAB"
        result = alternating_characters(s)
        self.assertEqual(result, 0)

    def test_give_aaabbb_return_4(self):
        s = "AAABBB"
        result = alternating_characters(s)
        self.assertEqual(result, 4)

    def test_give_empty_string(self):
        s = ""
        result = alternating_characters(s)
        self.assertEqual(result, 0)
