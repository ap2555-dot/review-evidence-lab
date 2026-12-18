import unittest

from evidence import ARCHIVES, Review, sample_sizes, verified_quotes


class Sampling(unittest.TestCase):
    def test_observed_run(self):
        self.assertEqual(sum(ARCHIVES), 63931)
        self.assertEqual(sample_sizes(ARCHIVES, 40), (40,) * 5)

    def test_sparse_games(self):
        self.assertEqual(sample_sizes([0, 21, 90], 40), (0, 21, 40))
        self.assertEqual(sum(sample_sizes(ARCHIVES, 500)), 2210)

    def test_invalid_boundaries(self):
        for counts, cap in [([2], 0), ([-1], 40), ([1.1], 2), ([2], True)]:
            with self.assertRaises(ValueError):
                sample_sizes(counts, cap)


class Citations(unittest.TestCase):
    review = Review("demo", "A", "1", 5, "Love the game. Joining is slow.")

    def check(self, *items):
        return list(verified_quotes([self.review], items))

    def test_positive_review_contains_complaint(self):
        self.assertEqual(self.check(("demo", "A", "1", "Joining is slow.")), ["matched"])

    def test_wrong_game_or_store(self):
        self.assertEqual(self.check(("demo", "B", "1", "Love"),
                                    ("other", "A", "1", "Love")), ["missing source"] * 2)

    def test_bad_quote_does_not_block_valid_one(self):
        self.assertEqual(self.check(*[("demo", "A", "1", text) for text in
                                      [" ", "Joining is fast.", "slow", "Love"]]),
                         ["unverified text", "unverified text", "matched", "repeated source"])

    def test_conflicting_records(self):
        with self.assertRaises(ValueError):
            list(verified_quotes([self.review, Review("demo", "A", "1", 1, "Different")], []))
