import unittest
from research import Quote, replay, sample, signals


class ResearchTests(unittest.TestCase):
    def test_prefix_stability(self):
        quotes = list(sample(300))
        full = list(signals(quotes))
        self.assertTrue(full)
        for n in range(1, 301):
            self.assertEqual(list(signals(quotes[:n])), [p for p in full if p[0] < n])

    def test_execution(self):
        q = [Quote(99, 100), Quote(2, 2.1), Quote(3, 3.2)]
        for side, expected in [(1, .9), (-1, -1.2)]:
            start, end, gross, net = next(replay(q, [(0, side)], 1))
            self.assertEqual((start, end), (1, 2))
            self.assertAlmostEqual(net, expected)
            self.assertLess(net, gross)

    def test_block_overlap_and_incomplete_trade(self):
        trades = list(replay(list(sample(6)), [(0, 1), (1, 1), (4, -1)], 2))
        self.assertEqual(len(trades), 1)

    def test_crossed_market(self):
        with self.assertRaises(ValueError):
            Quote(4, 3)
