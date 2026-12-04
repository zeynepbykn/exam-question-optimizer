from unittest import TestCase

from auth import hash_password, normalize_username, verify_password


class PasswordTests(TestCase):
    def test_password_hash_is_salted_and_can_be_verified(self):
        first = hash_password("DenemeParola42!")
        second = hash_password("DenemeParola42!")

        self.assertNotEqual(first, second)
        self.assertTrue(first.startswith("$argon2id$"))
        self.assertTrue(verify_password("DenemeParola42!", first))
        self.assertFalse(verify_password("YanlisParola", first))

    def test_rejects_invalid_password_lengths_and_hashes(self):
        for password in ("kisa", "a" * 129):
            with self.subTest(length=len(password)):
                with self.assertRaises(ValueError):
                    hash_password(password)
        self.assertFalse(verify_password("DenemeParola42!", "bozuk"))

    def test_normalizes_username_and_rejects_invalid_characters(self):
        self.assertEqual(normalize_username(" Sude_01 "), "sude_01")
        for username in ("", "ab", "sude zeynep", "a" * 41):
            with self.subTest(username=username):
                with self.assertRaises(ValueError):
                    normalize_username(username)
