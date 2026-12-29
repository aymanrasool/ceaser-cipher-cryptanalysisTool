"""Run with:  python -m unittest -v"""
import unittest

import caesar


class CaesarTests(unittest.TestCase):
    def test_1_encrypt_decrypt(self):
        self.assertEqual(caesar.encrypt("Hello, World!", 3), "Khoor, Zruog!")
        self.assertEqual(caesar.decrypt("Khoor, Zruog!", 3), "Hello, World!")

    def test_2_invalid_key(self):
        for bad in ("abc", "26", "-1", "2.5"):
            with self.assertRaises(ValueError):
                caesar.validate_key(bad)

    def test_3_empty_input(self):
        for bad in ("", "   ", "123 !!"):
            with self.assertRaises(ValueError):
                caesar.validate_text(bad)

    def test_4_wrong_key(self):
        self.assertNotEqual(caesar.decrypt("Khoor", 5), "Hello")

    def test_5_attack_finds_key(self):
        plain = "The quick brown fox jumps over the lazy dog and runs into the forest"
        key, text, _ = caesar.best_guess(caesar.encrypt(plain, 11))
        self.assertEqual((key, text), (11, plain))

    def test_6_wraparound_and_case(self):
        self.assertEqual(caesar.encrypt("xyz XYZ", 3), "abc ABC")

    def test_7_all_26_shifts(self):
        self.assertEqual(len(caesar.all_shifts("Khoor")), 26)

    def test_8_unsupported_letter(self):
        with self.assertRaises(ValueError):
            caesar.validate_text("caf\u00e9")


if __name__ == "__main__":
    unittest.main()
