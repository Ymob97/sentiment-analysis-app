"""
Unit tests for SentimentAnalysis package.
"""

import unittest

from SentimentAnalysis import sentiment_analyzer


class TestSentimentAnalyzer(unittest.TestCase):
    """Test suite for sentiment_analyzer()."""

    def test_sentiment_analyzer(self):
        """Tests sentiment labels for known inputs."""
        positive = sentiment_analyzer("I love working with Python")
        self.assertEqual(positive["label"], "SENT_POSITIVE")

        negative = sentiment_analyzer("I hate working with Python")
        self.assertEqual(negative["label"], "SENT_NEGATIVE")

        neutral = sentiment_analyzer("I am neutral on Python")
        self.assertEqual(neutral["label"], "SENT_NEUTRAL")


if __name__ == "__main__":
    unittest.main()