import unittest
from main import Deque, check_palindrome


class TestDeque(unittest.TestCase):
    def test_insert_and_display(self):
        dq = Deque()
        dq.insert_front("b")
        dq.insert_front("a")
        dq.insert_rear("c")
        self.assertEqual(dq.display(), ["a", "b", "c"])

    def test_delete_both_ends(self):
        dq = Deque()
        dq.insert_rear("a")
        dq.insert_rear("b")
        dq.insert_rear("c")
        self.assertEqual(dq.delete_front(), "a")
        self.assertEqual(dq.delete_rear(), "c")
        self.assertEqual(dq.display(), ["b"])

    def test_delete_empty(self):
        dq = Deque()
        self.assertIsNone(dq.delete_front())
        self.assertIsNone(dq.delete_rear())

    def test_palindrome(self):
        self.assertTrue(check_palindrome("madam"))
        self.assertTrue(check_palindrome("A man, a plan, a canal: Panama"))
        self.assertTrue(check_palindrome("12321"))

    def test_not_palindrome(self):
        self.assertFalse(check_palindrome("hello"))
        self.assertFalse(check_palindrome("python"))

    def test_empty_and_symbols_only(self):
        self.assertFalse(check_palindrome(""))
        self.assertFalse(check_palindrome("   "))
        self.assertFalse(check_palindrome("!!!"))


if __name__ == "__main__":
    unittest.main()
