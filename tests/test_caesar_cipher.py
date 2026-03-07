import unittest
from coe_number.caesar_cipher import caesar_cipher

class CaesarCipherTest(unittest.TestCase):
    def test_give_middle_Outz_shift_2(self):
        s = "middle-Outz"
        k = 2
        result = caesar_cipher(s, k)
        self.assertEqual(result, "okffng-Qwvb")

    def test_give_Always_Look_on_the_Bright_Side_of_Life_shift_5(self):
        s = "Always-Look-on-the-Bright-Side-of-Life"
        k = 5
        result = caesar_cipher(s, k)
        self.assertEqual(result, "Fqbfdx-Qtqp-ts-ymj-Gwnfmy-Xnij-tk-Qnkj")

    def test_give_cipher_shift_87(self):
        s = "cipher"
        k = 87 # 87 % 26 = 9
        result = caesar_cipher(s, k)
        self.assertEqual(result, "lryqna")

    def test_give_symbols_shift_5(self):
        s = "123!@#"
        k = 5
        result = caesar_cipher(s, k)
        self.assertEqual(result, "123!@#")

    def test_give_k_is_26(self):
        s = "HelloWorld"
        k = 26
        result = caesar_cipher(s, k)
        self.assertEqual(result, "HelloWorld")
