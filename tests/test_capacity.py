"""Tests for fictional parcels only."""
import unittest
from examples.capacity import history, review


class ParcelTests(unittest.TestCase):
    def test_history(self):
        self.assertEqual(history(), [
            ("birch", 2, 2, 0.5), ("cedar", 1, 1, 0.0),
            ("elm", 0, 0, None), ("pine", 1, 0, None)])

    def test_tie_and_capacity(self):
        result = review({"b": 7, "a": 7}, {"a": 1, "b": 1}, 1)
        self.assertEqual(result, {"selected": ["a"], "precision": 1,
                                  "recall": 0.5, "missed": 1})

    def test_empty_denominators(self):
        self.assertIsNone(review({"a": 1}, {"a": 0}, 1)["recall"])
        self.assertIsNone(review({"a": 1}, {"a": 1}, 0)["precision"])

    def test_invalid_inputs(self):
        for n in (-1, 2, True):
            with self.assertRaises(ValueError):
                review({"a": 1}, {"a": 1}, n)
        with self.assertRaises(ValueError):
            review({"a": 1}, {"b": 0}, 1)
        with self.assertRaises(ValueError):
            review({"a": 1}, {"a": 3}, 1)
