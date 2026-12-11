import unittest
from app import message


class AppTests(unittest.TestCase):
    def test_message(self):
        self.assertEqual(message(), "Hello from my Docker image!")


if __name__ == "__main__":
    unittest.main()