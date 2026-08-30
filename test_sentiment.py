"""Unit tests for sentiment scoring."""
import unittest
from sentiment import label, score

class TestSentiment(unittest.TestCase):
    def test_positive(self):
        self.assertGreater(score("I love this amazing product"), 0)

    def test_negative(self):
        self.assertLess(score("This is terrible and awful"), 0)

    def test_neutral(self):
        self.assertEqual(score("it is okay"), 0.0)

    def test_negation(self):
        self.assertLess(score("not good"), 0)

    def test_labels(self):
        self.assertEqual(label("great product"), "positive")
        self.assertEqual(label("terrible service"), "negative")
        self.assertEqual(label("it is fine"), "neutral")

if __name__ == "__main__":
    unittest.main()
