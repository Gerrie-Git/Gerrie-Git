import unittest

from game import check_guess


class CheckGuessTest(unittest.TestCase):
    def test_results(self):
        self.assertEqual(check_guess(1, 50), "low")
        self.assertEqual(check_guess(99, 50), "high")
        self.assertEqual(check_guess(50, 50), "correct")


if __name__ == "__main__":
    unittest.main()
