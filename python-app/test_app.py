
import unittest
from app import greet, add_numbers


class TestApplication(unittest.TestCase):

    def test_greeting(self):
        self.assertEqual(
            greet("DevOps"),
            "Hello, DevOps! Welcome to secure CI/CD."
        )

    def test_add_numbers(self):
        self.assertEqual(add_numbers(10, 20), 30)

    def test_add_zero(self):
        self.assertEqual(add_numbers(5, 0), 5)


if __name__ == "__main__":
    unittest.main()
